#!/usr/bin/env python3
"""Read-only PlayON Pages availability monitor with incident de-duplication."""
import json
import os
import smtplib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from email.message import EmailMessage
from datetime import datetime, timezone

TARGET_URL = os.getenv("PLAYON_SITE_URL", "https://playon-2-0.pages.dev/")
PROXY_URL = os.getenv("PLAYON_PROXY_URL", "https://playon-custom-stream-proxy.playon2.workers.dev/")
INCIDENT_TITLES = {
    "website": "[PlayON Monitor] Website availability incident",
    "proxy": "[PlayON Monitor] Stream Proxy availability incident",
}
TIMEOUT = 15
RETRIES = 2
GITHUB_API = "https://api.github.com"
WATCHED_WORKFLOWS = {
    "PlayON Auto Playlist Updater",
    "PlayON All-Source Speed Tier Analyzer",
    "PlayON All Servers Master Analysis",
    "PlayON All Sources Master Auto Builder",
    "PlayON Bangladesh India Source Discovery",
    "PlayON Worldwide Source Discovery",
    "PlayON Smart Channel Speed Checker",
    "AynaOTT Primary PR Validation",
}

def request(url, method="GET", headers=None, data=None, timeout=TIMEOUT, max_bytes=65536):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.status, response.read(max_bytes)

def check_proxy():
    """Probe the Worker root without requesting or relaying any stream."""
    attempts = []
    for attempt in range(RETRIES + 1):
        started = time.perf_counter()
        try:
            status, body = request(PROXY_URL, headers={
                "User-Agent": "PlayON-Reliability-Monitor/1.0",
                "Accept": "text/plain,*/*",
                "Cache-Control": "no-cache",
            })
            elapsed = round((time.perf_counter() - started) * 1000, 1)
            ok = status == 200 or (status == 400 and body.strip() == b"Missing url parameter.")
            attempts.append({"ok": ok, "status": status, "latency_ms": elapsed,
                             "bytes_read": len(body), "error": None})
            if ok:
                return True, attempts
        except urllib.error.HTTPError as exc:
            body = exc.read(65536)
            elapsed = round((time.perf_counter() - started) * 1000, 1)
            ok = exc.code == 400 and body.strip() == b"Missing url parameter."
            attempts.append({"ok": ok, "status": exc.code, "latency_ms": elapsed,
                             "bytes_read": len(body), "error": None if ok else "HTTPError"})
            if ok:
                return True, attempts
        except Exception as exc:
            attempts.append({"ok": False, "status": None, "latency_ms": None,
                             "bytes_read": 0, "error": type(exc).__name__})
        if attempt < RETRIES:
            time.sleep(3)
    return False, attempts

def check_site():
    attempts = []
    for attempt in range(RETRIES + 1):
        started = time.perf_counter()
        try:
            status, body = request(TARGET_URL, headers={
                "User-Agent": "PlayON-Reliability-Monitor/1.0",
                "Accept": "text/html,*/*",
                "Cache-Control": "no-cache",
            })
            elapsed = round((time.perf_counter() - started) * 1000, 1)
            ok = 200 <= status < 400 and len(body) > 0
            attempts.append({"ok": ok, "status": status, "latency_ms": elapsed,
                             "bytes_read": len(body), "error": None})
            if ok:
                return True, attempts
        except urllib.error.HTTPError as exc:
            attempts.append({"ok": False, "status": exc.code, "latency_ms": None,
                             "bytes_read": 0, "error": "HTTPError"})
        except Exception as exc:
            attempts.append({"ok": False, "status": None, "latency_ms": None,
                             "bytes_read": 0, "error": type(exc).__name__})
        if attempt < RETRIES:
            time.sleep(3)
    return False, attempts

def github_headers(token):
    return {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "PlayON-Reliability-Monitor"}

def get_open_incident(repo, token, incident_title):
    url = f"{GITHUB_API}/repos/{repo}/issues?state=open&per_page=100"
    _, raw = request(url, headers=github_headers(token))
    issues = json.loads(raw.decode("utf-8"))
    for item in issues:
        if "pull_request" not in item and item.get("title") == incident_title:
            return item
    return None

def create_incident(repo, token, incident_title, target_url, attempts):
    url = f"{GITHUB_API}/repos/{repo}/issues"
    body = {
        "title": incident_title,
        "body": "Automated PlayON website monitor detected repeated availability failures.\n\n"
                + "Target: " + target_url + "\n\n"
                + "Attempts:\n" + json.dumps(attempts, indent=2)
                + "\n\nThis incident will be closed automatically after a successful check."
    }
    _, raw = request(url, "POST", {**github_headers(token), "Content-Type": "application/json"},
                     json.dumps(body).encode("utf-8"))
    return json.loads(raw.decode("utf-8"))

def close_incident(repo, token, issue_number):
    url = f"{GITHUB_API}/repos/{repo}/issues/{issue_number}"
    payload = json.dumps({"state": "closed"}).encode("utf-8")
    request(url, "PATCH", {**github_headers(token), "Content-Type": "application/json"}, payload)

def notify_telegram(subject, message):
    token, chat_id = os.getenv("TELEGRAM_BOT_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Telegram alert skipped: TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID secret missing.")
        return
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = urllib.parse.urlencode({"chat_id": chat_id, "text": f"{subject}\n\n{message}"}).encode()
    request(url, "POST", {"Content-Type": "application/x-www-form-urlencoded"}, payload)

def notify_email(subject, message):
    host, user, password = (os.getenv("SMTP_HOST"), os.getenv("SMTP_USER"),
                            os.getenv("SMTP_PASSWORD"))
    recipient = os.getenv("ALERT_EMAIL_TO")
    sender = os.getenv("ALERT_EMAIL_FROM") or user
    if not all([host, user, password, recipient, sender]):
        print("Email alert skipped: SMTP_HOST, SMTP_USER, SMTP_PASSWORD, ALERT_EMAIL_TO secrets required.")
        return
    port = int(os.getenv("SMTP_PORT") or "587")
    mail = EmailMessage()
    mail["Subject"], mail["From"], mail["To"] = subject, sender, recipient
    mail.set_content(message)
    with smtplib.SMTP(host, port, timeout=20) as smtp:
        smtp.starttls()
        smtp.login(user, password)
        smtp.send_message(mail)

def notify_all(subject, message):
    errors = []
    for fn in (notify_telegram, notify_email):
        try:
            fn(subject, message)
        except Exception as exc:
            errors.append(f"{fn.__name__}: {type(exc).__name__}: {exc}")
    if errors:
        print("Notification errors: " + "; ".join(errors))

def latest_watched_runs(runs):
    """Return the newest run for each monitored workflow (API order is newest first)."""
    latest = {}
    for run in runs:
        name = run.get("name")
        if name in WATCHED_WORKFLOWS and name not in latest:
            latest[name] = run
    return latest

def check_workflow_runs(repo, token):
    """Create one incident per failing automation and close it after a successful rerun."""
    url = f"{GITHUB_API}/repos/{repo}/actions/runs?branch=main&per_page=100"
    _, raw = request(url, headers=github_headers(token), timeout=20, max_bytes=1_000_000)
    document = json.loads(raw.decode("utf-8"))
    latest = latest_watched_runs(document.get("workflow_runs", []))
    for name, run in latest.items():
        if run.get("status") != "completed":
            continue
        title = f"[PlayON Monitor] Workflow failure: {name}"
        try:
            incident = get_open_incident(repo, token, title)
        except Exception as exc:
            print(f"Could not read workflow incident for {name}: {type(exc).__name__}: {exc}")
            continue

        conclusion = run.get("conclusion")
        run_url = run.get("html_url", "")
        details = (
            f"Workflow: {name}\n"
            f"Conclusion: {conclusion}\n"
            f"Branch: {run.get('head_branch', 'unknown')}\n"
            f"Run created: {run.get('created_at', 'unknown')}\n"
            f"Run: {run_url}\n\n"
            "The monitor will close this incident automatically after the latest run succeeds."
        )
        if conclusion in {"failure", "timed_out", "action_required"}:
            if incident is None:
                try:
                    issue = {
                        "title": title,
                        "body": "Automated PlayON GitHub Actions monitor detected a failed workflow.\n\n" + details
                    }
                    _, response = request(
                        f"{GITHUB_API}/repos/{repo}/issues", "POST",
                        {**github_headers(token), "Content-Type": "application/json"},
                        json.dumps(issue).encode("utf-8")
                    )
                    created = json.loads(response.decode("utf-8"))
                    notify_all(f"🚨 PlayON automation failed: {name}", details +
                               f"\nGitHub incident: {created.get('html_url', '')}")
                    print(f"Opened workflow incident for {name}: {created.get('html_url', '')}")
                except Exception as exc:
                    print(f"Could not create workflow incident for {name}: {type(exc).__name__}: {exc}")
            else:
                print(f"Workflow incident for {name} remains open; duplicate alerts suppressed.")
        elif conclusion == "success" and incident is not None:
            try:
                close_incident(repo, token, incident["number"])
                notify_all(f"✅ PlayON automation recovered: {name}", details)
                print(f"Closed recovered workflow incident for {name}.")
            except Exception as exc:
                print(f"Could not close workflow incident for {name}: {type(exc).__name__}: {exc}")

def main():
    repo = os.getenv("GITHUB_REPOSITORY", "")
    token = os.getenv("GITHUB_TOKEN", "")
    checks = [
        ("website", "PlayON website", TARGET_URL, check_site),
        ("proxy", "PlayON Stream Proxy", PROXY_URL, check_proxy),
    ]
    results = []
    now = datetime.now(timezone.utc).isoformat()

    for key, label, target, checker in checks:
        healthy, attempts = checker()
        results.append((key, label, target, healthy, attempts))
        print(json.dumps({"service": label, "target": target, "checked_at_utc": now,
                          "healthy": healthy, "attempts": attempts}, indent=2))

    if not repo or not token:
        print("GitHub incident tracking unavailable; repository token missing.")
        return 0 if all(item[3] for item in results) else 1

    for key, label, target, healthy, attempts in results:
        incident_title = INCIDENT_TITLES[key]
        try:
            incident = get_open_incident(repo, token, incident_title)
        except Exception as exc:
            print(f"Could not read {label} incident state: {type(exc).__name__}: {exc}")
            continue

        if not healthy:
            if incident is None:
                try:
                    incident = create_incident(repo, token, incident_title, target, attempts)
                    details = (f"Service: {label}\nTarget: {target}\nTime (UTC): {now}\n"
                               f"Attempts: {json.dumps(attempts)}\n"
                               f"GitHub incident: {incident.get('html_url', '')}")
                    notify_all(f"🚨 {label} is not responding", details)
                except Exception as exc:
                    print(f"Could not create {label} incident: {type(exc).__name__}: {exc}")
            else:
                print(f"Existing {label} incident #{incident.get('number')} remains open; duplicate alerts suppressed.")
        elif incident is not None:
            try:
                close_incident(repo, token, incident["number"])
                details = (f"Service: {label}\nTarget: {target}\nRecovered at (UTC): {now}\n"
                           f"Latest response: {json.dumps(attempts[-1])}")
                notify_all(f"✅ {label} recovered", details)
            except Exception as exc:
                print(f"Could not close {label} incident: {type(exc).__name__}: {exc}")
        else:
            print(f"{label} check passed; no active incident.")

    try:
        check_workflow_runs(repo, token)
    except Exception as exc:
        # Workflow monitoring must not suppress the independent website/proxy checks.
        print(f"Could not inspect GitHub Actions workflow health: {type(exc).__name__}: {exc}")

    return 0 if all(item[3] for item in results) else 1

if __name__ == "__main__":
    sys.exit(main())
