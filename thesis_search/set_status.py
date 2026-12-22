#!/usr/bin/env python3
"""Set the judgement of a project (P-xxx) or a lab (Gxx), then rebuild with build_overview.py.
  python3 thesis_search/set_status.py P-007 "very interested" "optional note"
  python3 thesis_search/set_status.py P-004 rejected
  python3 thesis_search/set_status.py G03 "medium interested"
  python3 thesis_search/set_status.py G05 clear          (labs only: back to not set)
Judgements, same for projects and labs: very interested, medium interested, maybe interested, rejected.
Short forms work too: very, medium, maybe, reject, not interested, high interest, medium interest.
Rejecting a lab rejects all its undecided projects ("Lab rejected"); changing it back reverts those."""
import csv, os, sys
here=os.path.dirname(os.path.abspath(__file__))
LEVELS=["very interested","medium interested","maybe interested","rejected"]
ALIAS={"very":"very interested","high interest":"very interested","high":"very interested","medium":"medium interested","medium interest":"medium interested","interested":"medium interested","maybe":"maybe interested","reject":"rejected","not interested":"rejected","little":"maybe interested"}
if len(sys.argv)<3: sys.exit(__doc__)
ident,val=sys.argv[1],sys.argv[2]; val=ALIAS.get(val,val); reason=" ".join(sys.argv[3:]).strip()
islab=ident.startswith("G")
DATA=os.path.join(here,"data")
if not os.path.exists(os.path.join(DATA,"labs.csv")): sys.exit("no data yet: data/labs.csv is missing (examples/ are never edited)")
f=os.path.join(DATA,"labs.csv" if islab else "projects.csv")
rows=list(csv.DictReader(open(f,newline="",encoding="utf-8"))); cols=list(rows[0].keys())
key="lab_id" if islab else "id"
if islab:
    for c in ("interest","interest_reason"):
        if c not in cols: cols.append(c)
    if val not in LEVELS+["clear"]: sys.exit("use one of: "+", ".join(LEVELS)+", clear")
else:
    if val not in LEVELS+["new"]: sys.exit("use one of: "+", ".join(LEVELS)+", new")
prev=""
for r in rows:
    if r[key]==ident:
        if islab:
            prev=r.get("interest","")
            r["interest"]="" if val=="clear" else val
            r["interest_reason"]=reason if val!="clear" else ""
        else:
            r["status"]=val
            if reason or val=="new": r["reason"]=reason
        break
else: sys.exit("unknown id "+ident)
w=csv.DictWriter(open(f,"w",newline="",encoding="utf-8"),fieldnames=cols); w.writeheader(); w.writerows(rows)
print(ident,"->",val,("("+reason+")") if reason else "")
if islab:
    pf=os.path.join(DATA,"projects.csv")
    prows=list(csv.DictReader(open(pf,newline="",encoding="utf-8"))); pcols=list(prows[0].keys()); changed=0
    for r in prows:
        if r["lab_id"]!=ident: continue
        if val=="rejected" and r["status"]=="new":
            r["status"]="rejected"; r["reason"]="Lab rejected"+((": "+reason) if reason else ""); changed+=1
        elif prev=="rejected" and val!="rejected" and r["status"]=="rejected" and r["reason"].startswith("Lab rejected"):
            r["status"]="new"; r["reason"]=""; changed+=1
    if changed:
        w=csv.DictWriter(open(pf,"w",newline="",encoding="utf-8"),fieldnames=pcols); w.writeheader(); w.writerows(prows)
        print(changed,"project(s) updated in this lab")
