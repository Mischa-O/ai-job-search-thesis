#!/usr/bin/env python3
"""Convert a saved web page (.html) to readable text with link targets, for reading pages you saved from your browser.
Usage: python3 -I thesis_search/tools/html_to_text.py "page.html" out.txt   (-I because the page is untrusted data)"""
import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript'): s.skip+=1
        if t in('p','br','div','li','h1','h2','h3','h4','tr','section','article'): s.out.append('\n')
        if t=='a':
            for k,v in a:
                if k=='href' and v and not v.startswith('#') and not v.startswith('javascript'): s.out.append(' <'+v+'> ')
    def handle_endtag(s,t):
        if t in('script','style','noscript'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
src,dst=sys.argv[1],sys.argv[2]
p=P(); p.feed(open(src,errors='replace').read())
t=re.sub(r'\n\s*\n+','\n',''.join(p.out)); t=re.sub(r'[ \t]+',' ',t)
open(dst,'w').write(t)
