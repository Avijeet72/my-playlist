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
INCIDENT_TITLE = "[PlayON Monitor] Website availability incident"
TIMEOUT = 15
RETRIES = 2
GITHUB_API = "https://api.github.com"

def request(url, method="GET", headers=None, data=None, timeout=TIMEOUT):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.status, response.read(65536)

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

def get_open_incident(repo, token):
    url = f"{GITHUB_API}/repos/{repo}/issues?state=open&per_page=100"
    _, raw = request(url, headers=github_headers(token))
    issues = json.loads(raw.decode("utf-8"))
    for item in issues:
        if "pull_request" not in item and item.get("title") == INCIDENT_TITLE:
            return item
    return None

def create_incident(repo, token, attempts):
    url = f"{GITHUB_API}/repos/{repo}/issues"
    body = {
        "title": INCIDENT_TITLE,
        "body": "Automated PlayON website monitor detected repeated availability failures.\n\n"
                + "Target: " + TARGET_URL + "\n\n"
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

def main():
    repo = os.getenv("GITHUB_REPOSITORY", "")
    token = os.getenv("GITHUB_TOKEN", "")
    ok, attempts = check_site()
    now = datetime.now(timezone.utc).isoformat()
    print(json.dumps({"target": TARGET_URL, "checked_at_utc": now,
                      "healthy": ok, "attempts": attempts}, indent=2))

    if not repo or not token:
        print("GitHub incident tracking unavailable; repository token missing.")
        return 0 if ok else 1

    try:
        incident = get_open_incident(repo, token)
    except Exception as exc:
        print(f"Could not read incident state: {type(exc).__name__}: {exc}")
        return 0 if ok else 1

    if not ok:
        if incident is None:
            try:
                incident = create_incident(repo, token, attempts)
                details = (f"Target: {TARGET_URL}\nTime (UTC): {now}\n"
                           f"Attempts: {json.dumps(attempts)}\n"
                           f"GitHub incident: {incident.get('html_url', '')}")
                notify_all("🚨 PlayON website is not responding", details)
            except Exception as exc:
                print(f"Could not create incident: {type(exc).__name__}: {exc}")
        else:
            print(f"Existing incident #{incident.get('number')} remains open; duplicate alerts suppressed.")
        return 1

    if incident is not None:
        try:
            close_incident(repo, token, incident["number"])
            details = (f"Target: {TARGET_URL}\nRecovered at (UTC): {now}\n"
                       f"Latest response: {json.dumps(attempts[-1])}")
            notify_all("✅ PlayON website recovered", details)
        except Exception as exc:
            print(f"Could not close incident: {type(exc).__name__}: {exc}")
    else:
        print("PlayON website check passed; no active incident.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
