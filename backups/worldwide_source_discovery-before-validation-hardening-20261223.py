#!/usr/bin/env python3
"""Report-only worldwide public M3U discovery. No geo-block bypass or playlist mutation."""
import json, os, re, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/"reports"; API="https://api.github.com"
TOKEN=os.environ.get("GITHUB_TOKEN",""); HEAD={"User-Agent":"PlayON-Worldwide-Discovery/1.0","Accept":"application/vnd.github+json",**({"Authorization":"Bearer "+TOKEN} if TOKEN else {})}
QUERIES=["iptv m3u playlist worldwide","free to air tv m3u","FAST channels m3u playlist","international tv channels playlist m3u8","public television live stream m3u8","global iptv playlist","open tv channels m3u","europe america asia africa tv playlist"]
def get(url,extra=None,limit=2000000):
 r=urllib.request.Request(url,headers={**HEAD,**(extra or {})})
 with urllib.request.urlopen(r,timeout=12) as x:
  b=x.read(limit+1)
  if len(b)>limit: raise ValueError("response_too_large")
  return x.status,b
def api(url): return json.loads(get(url,limit=15000000)[1].decode())
def repositories():
 found={}
 for q in QUERIES:
  try:
   data=api(API+"/search/repositories?q="+urllib.parse.quote(q+" fork:false")+"&sort=updated&order=desc&per_page=50")
   for r in data.get("items",[]):
    if r.get("archived") or not r.get("full_name"): continue
    k=r["full_name"].lower()
    z=found.setdefault(k,{"repository":r["full_name"],"url":r.get("html_url",""),"description":(r.get("description") or "")[:250],"updated":r.get("updated_at",""),"stars":r.get("stargazers_count",0)})
    z.setdefault("queries",[]).append(q)
  except Exception: pass
  time.sleep(.12)
 return sorted(found.values(),key=lambda x:(x["updated"],x["stars"]),reverse=True)
def files(owner,repo):
 meta=api(f"{API}/repos/{owner}/{repo}"); branch=meta.get("default_branch") or "main"
 tree=api(f"{API}/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(branch,safe='')}?recursive=1")
 return [(x["path"],branch) for x in tree.get("tree",[]) if x.get("type")=="blob" and int(x.get("size") or 0)<=2000000 and x.get("path","").lower().endswith((".m3u",".m3u8",".m3u.txt","playlist.txt"))][:20],(meta.get("license") or {}).get("spdx_id","UNKNOWN")
def parse(raw):
 lines=raw.replace("\r\n","\n").replace("\r","\n").split("\n"); groups=[]; cur=[]
 for line in lines:
  s=line.strip()
  if not s: continue
  if s.upper().startswith("#EXTINF"):
   if cur: groups.append(cur)
   cur=[line]
  elif cur: cur.append(line)
 if cur: groups.append(cur)
 out=[]
 for g in groups:
  ext=next((x.strip() for x in g if x.strip().upper().startswith("#EXTINF")),"")
  url=next((x.strip() for x in reversed(g) if x.strip().lower().startswith(("http://","https://")) and not x.strip().startswith("#")),"")
  if not ext or not url: continue
  a={k.lower():v for k,v in re.findall(r'([\w-]+)="([^"]*)"',ext)}
  out.append({"extinf":ext,"channel_name":ext.rsplit(",",1)[-1].strip() if "," in ext else a.get("tvg-name",""),"tvg_name":a.get("tvg-name",""),"tvg_id":a.get("tvg-id",""),"tvg_logo":a.get("tvg-logo",""),"group_title":a.get("group-title",""),"stream_url":url})
 return out
def probe(url):
 start=time.monotonic()
 try:
  code,b=get(url,{"Range":"bytes=0-65535","Accept":"*/*"},131072); elapsed=round(time.monotonic()-start,3)
  if not 200<=code<300 or not b: return "UNCERTAIN",f"http_{code}_empty",elapsed
  if b.lstrip().startswith(b"#EXTM3U"):
   child=next((x.strip() for x in b.decode("utf-8","replace").splitlines() if x.strip() and not x.lstrip().startswith("#")),"")
   if not child: return "UNCERTAIN","manifest_no_child",elapsed
   cc,cb=get(urllib.parse.urljoin(url,child),{"Range":"bytes=0-65535"},131072)
   if not 200<=cc<300 or not cb: return "UNCERTAIN",f"child_http_{cc}",elapsed
  tier="STRONG" if elapsed<=2.5 else "MEDIUM" if elapsed<=6 else "WEAK"
  return tier,"HTTP/HLS response validated",elapsed
 except urllib.error.HTTPError as e: return ("DEAD" if e.code in (404,410) else "UNCERTAIN"),f"http_{e.code}",round(time.monotonic()-start,3)
 except Exception as e: return "UNCERTAIN",type(e).__name__,round(time.monotonic()-start,3)
def main():
 OUT.mkdir(exist_ok=True); repos=repositories(); found=[]; errors=[]; scanned=0; seen=set()
 for repo in repos[:180]:
  owner,name=repo["repository"].split("/",1)
  try:
   plist,lic=files(owner,name)
   for path,branch in plist:
    if scanned>=350: break
    raw=f"https://raw.githubusercontent.com/{owner}/{name}/{urllib.parse.quote(branch,safe='')}/{urllib.parse.quote(path,safe='/')}"
    try:
     data=get(raw)[1].decode("utf-8-sig","replace"); scanned+=1
     for e in parse(data):
      key=(e["stream_url"],re.sub(r"[^a-z0-9]","",e["channel_name"].lower()))
      if key in seen: continue
      seen.add(key); found.append({**e,"source_repository":repo["repository"],"source_repository_url":repo["url"],"source_file":path,"source_file_url":f"https://github.com/{owner}/{name}/blob/{branch}/{path}","repository_license":lic,"rights_status":"PENDING_REVIEW"})
    except Exception as e: errors.append({"repo":repo["repository"],"file":path,"error":type(e).__name__})
   if scanned>=350: break
  except Exception as e: errors.append({"repo":repo["repository"],"error":type(e).__name__})
 found=found[:500]
 for e in found:
  e["tier"],e["probe_result"],e["latency_seconds"]=probe(e["stream_url"])
  e["global_access_status"]="GLOBAL_ACCESS_UNVERIFIED"
  e["approval_status"]="PENDING_MANUAL_REVIEW" if e["tier"] in ("STRONG","MEDIUM","WEAK") else "DO_NOT_APPROVE"
 counts={t:sum(x["tier"]==t for x in found) for t in ("STRONG","MEDIUM","WEAK","UNCERTAIN","DEAD")}
 now=datetime.now(timezone.utc).isoformat()
 report={"generated_at_utc":now,"scope":"Worldwide public GitHub M3U repositories","repositories_found":len(repos),"repositories_scanned":min(180,len(repos)),"playlist_files_scanned":scanned,"candidate_count":len(found),"quality_counts":counts,"global_access_verified":0,"candidates":found,"scan_errors":errors[:100],"notice":"Single-region probes cannot prove worldwide access. Geo-restrictions are not bypassed. Public visibility is not proof of copyright or redistribution permission. Report only; no player playlist changed."}
 (OUT/"worldwide-sources-latest.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 md=["# PlayON Worldwide Source Discovery","",f"- Generated UTC: {now}",f"- Repositories found/scanned: {len(repos)}/{min(180,len(repos))}",f"- Playlist files scanned: {scanned}",f"- Unique channel/URL candidates: {len(found)}","", "## Quality counts"]
 md += [f"- {k}: {v}" for k,v in counts.items()]
 md += ["","Worldwide availability is unverified because this runs from one GitHub region. Geo-blocks are not bypassed. Rights and playback need manual review.",""]
 for e in found:
  md += [f"## {e['channel_name'] or e['tvg_name'] or 'Unnamed channel'}",f"- EXTINF: {e['extinf']}",f"- tvg-name: {e['tvg_name'] or 'not set'}",f"- Logo: {e['tvg_logo'] or 'not set'}",f"- Group: {e['group_title'] or 'not set'}",f"- Stream: {e['stream_url']}",f"- Tier: {e['tier']} ({e['probe_result']}; {e['latency_seconds']}s)",f"- Global access: {e['global_access_status']}",f"- Repository/license: {e['source_repository']} / {e['repository_license']}",f"- Playlist: {e['source_file_url']}",f"- Approval: {e['approval_status']}",""]
 (OUT/"worldwide-sources-latest.md").write_text("\n".join(md)+"\n",encoding="utf-8")
 status={"status":"success","generated_at_utc":now,"repositories_found":len(repos),"repositories_scanned":min(180,len(repos)),"playlist_files_scanned":scanned,"candidates":len(found),"quality_counts":counts,"global_access_verified":0,"global_access_unverified":len(found)}
 (OUT/"worldwide-discovery-status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(f"Worldwide scan complete: {len(found)} candidates; {counts}")
if __name__=="__main__": main()
