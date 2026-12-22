#!/usr/bin/env python3
"""Build overview.html from data/labs.csv and data/projects.csv.
Usage: python3 thesis_search/build_overview.py
Reads data/ if it has labs.csv, otherwise the invented examples/*.example.csv
(then the page is written to examples/overview.example.html, which is committed).
Judgements for projects and labs: very interested, medium interested, maybe interested, rejected (reason optional).
Projects start as "new"; labs start empty."""
import csv, json, os, sys
here=os.path.dirname(os.path.abspath(__file__))
STATUSES=["new","very interested","medium interested","maybe interested","rejected"]
INTERESTS=["","very interested","medium interested","maybe interested","rejected"]
DATA=os.path.join(here,'data' if os.path.exists(os.path.join(here,'data','labs.csv')) else 'examples')
def rd(n):
    if os.path.basename(DATA)=='examples': n=n.replace('.csv','.example.csv')
    with open(os.path.join(DATA,n),newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
labs,projects=rd('labs.csv'),rd('projects.csv')
lids={g['lab_id'] for g in labs}
import re
def derive_sem(t):
    """yes = listed as semester project / practical work; no = listed only as a thesis; unknown = level not stated."""
    x=t or ""
    if re.search(r"semester|practical work|\bSP\b|\bS\b",x,re.I): return "yes"
    if re.search(r"thesis|\bMT\b|\bBT\b",x,re.I): return "no"
    return "unknown"
for p in projects:
    if not p.get('sem_listed'): p['sem_listed']=derive_sem(p.get('type',''))
for g in labs:
    g.setdefault('interest',''); g.setdefault('interest_reason',''); g.setdefault('unreadable','')
    if g['interest'] not in INTERESTS: print('WARN',g['lab_id'],'unknown interest',g['interest'])
for p in projects:
    if p['status'] not in STATUSES: print("WARN",p['id'],"unknown status",p['status'])
    if p['lab_id'] not in lids: print("WARN",p['id'],"unknown lab",p['lab_id'])
data=json.dumps({"labs":labs,"projects":projects,"statuses":STATUSES,"interests":INTERESTS},ensure_ascii=False).replace("</","<\\/")
html=open(os.path.join(here,'overview_template.html'),encoding='utf-8').read().replace("__DATA__",data)
OUT=os.path.join(here,'examples','overview.example.html') if os.path.basename(DATA)=='examples' else os.path.join(here,'overview.html')
open(OUT,'w',encoding='utf-8').write(html)
print("wrote overview.html:",len(projects),"projects,",len(labs),"labs from",os.path.basename(DATA)+"/ ->",os.path.relpath(OUT,here))
