#!/usr/bin/env python3
"""Builds public/index.html from tools/home.html and public/data/reviews.json, and keeps the menu and footer the same on every page.
The page is a hub: every TurnKey division with a link to its own site, then the 4 and 5-star Airbnb reviews. No offers here (Kyle, 29 Dec 2026).
public/data/reviews.json is only the built-in copy. Visitors get the live feed from /api/reviews (src/worker.js).
Run: python3 tools/build.py"""
import json,html,re,pathlib,datetime
R=pathlib.Path(__file__).resolve().parent.parent; e=html.escape
LOGO='<svg class="logo" viewBox="-1 3 161 139" aria-hidden="true" focusable="false"><g fill="none" stroke="{s}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M6 68 L79.5 10 L153 68"/><path d="M128 18 L128 48"/><path d="M18 60 L18 134 L55 134"/><path d="M141 60 L141 134 L104 134"/></g><g class="tkk" fill="#FF474F"><path fill-rule="evenodd" d="M52.0 64 a27.5 27.5 0 1 0 55.0 0 a27.5 27.5 0 1 0 -55.0 0 Z M66.5 64 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 Z"/><path d="M71 86 L88 86 L88 132.5 A8.5 8.5 0 0 1 71 132.5 Z M87 104 L96.0 104 Q97.5 104 97.5 105.5 L97.5 111.0 Q97.5 112.5 96.0 112.5 L87 112.5 ZM87 122 L96.0 122 Q97.5 122 97.5 123.5 L97.5 129.0 Q97.5 130.5 96.0 130.5 L87 130.5 Z"/></g></svg>'
TICK='<svg class="tick" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2"/></svg>'
STAR='<svg{c} viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L10 14.9l-5.2 2.7 1-5.8L1.6 7.7l5.8-.8z"/></svg>'
# name, what it is, site ('' = coming soon). When Pro or the Marketplace opens, add its address here.
DIV=[('Stays','Places to stay on the Gold Coast and in Brisbane.','turnkeystays.com.au'),
('BnBs','Systems and consulting that help Airbnbs perform.','turnkeybnbs.com.au'),
('Access','Key safes in Main Beach, open 5:30am to 10:30pm.','turnkeyaccess.com.au'),
('Services','Extras for your stay, like a stocked fridge.','turnkeyservices.com.au'),
('Pro','Products that make a BnB stand out.',''),
('BnBs Marketplace','One place to find your next BnB.','')]
def row(d):
    k,what,site=d; ident=k.lower().replace(' ','-')
    inner=f'{LOGO.format(s="#222222")}<span class="dr-n"><b>TurnKey <i>{k}</i></b><span>{e(what)}</span></span>'
    return (f'<li id="{ident}"><a class="dr" href="https://{site}" rel="noopener">{inner}<span class="dr-u">{site}<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M10.500 5l5 5-5 5"/></svg></span></a></li>' if site else f'<li id="{ident}"><div class="dr dr-s">{inner}<span class="dr-u">Coming soon</span></div></li>')
def month(m): return datetime.date.fromisoformat(m+'-01').strftime('%B %Y')
def rev(r):
    n=r['stars']; s=STAR.format(c='')*n+STAR.format(c=' class="off"')*(5-n)
    rep=f'<p class="rv-a"><b>Our reply</b>{e(r["reply"])}</p>' if r.get('reply') else ''
    return f'<li class="rv"><span class="rv-s" role="img" aria-label="{n} out of 5 stars">{s}</span><blockquote>{e(r["text"])}</blockquote>{rep}<p class="rv-w-o"><b>{e(r["name"])}</b><span>{e(r["area"])} · {month(r["month"])}</span></p></li>'
F=json.loads((R/'public/data/reviews.json').read_text()); RV=F['reviews']
top=[r for r in RV if r['stars']==5 and 60<=len(r['text'])<=220][:24]   # same rule as home.js
NAV='<nav class="main" aria-label="Main"><a href="/#divisions">Our divisions</a><a href="/#reviews">Reviews</a><a class="btn" href="/contact/">Get in touch</a></nav>'
MNAV='<nav aria-label="Mobile"><a href="/">Home</a><a href="/#divisions">Our divisions</a><a href="/#reviews">Reviews</a><a href="/contact/">Contact</a></nav>'
LINKS='<div class="links">'+''.join(f'<a href="https://{s}" rel="noopener">TurnKey {k}</a>' for k,_,s in DIV if s)+'<a href="/#reviews">Airbnb reviews</a><a href="/contact/">Contact</a></div>'
def shell(t):
    t=re.sub(r'<nav class="main".*?</nav>',lambda m:NAV,t,flags=re.S); t=re.sub(r'<nav aria-label="Mobile">.*?</nav>',lambda m:MNAV,t,flags=re.S)
    t=re.sub(r'<div class="links">.*?</div>',lambda m:LINKS,t,flags=re.S); return re.sub(r'<section class="techband".*?</section>\n?','',t,flags=re.S)
t=(R/'tools/home.html').read_text()
for a,b in {'{{LOGO}}':LOGO.format(s='#222222'),'{{TICK}}':TICK,'{{STAR}}':STAR.format(c=''),'{{DIVS}}':'\n'.join(map(row,DIV)),'{{AVG}}':f'{F["average"]:.2f}','{{ROW1}}':''.join(map(rev,top[::2])),'{{ROW2}}':''.join(map(rev,top[1::2])),'{{ALL}}':''.join(map(rev,RV[:9]))}.items(): t=t.replace(a,b)
assert '{{' not in t
(R/'public/index.html').write_text(shell(t))
for p in ['404.html',*(f'{d}/index.html' for d in ('contact','privacy','terms','refunds','cookies','disclaimer'))]:
    f=R/'public'/p; f.write_text(shell(f.read_text()))
print('home',len(t),'reviews',len(RV))
