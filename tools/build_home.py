#!/usr/bin/env python3
"""Builds public/index.html from tools/home.html plus data/reviews.json and data/clients.json.
Reviews: exact public Airbnb wording only. Clients: real words only; the section is left out while clients.json is empty.
python3 tools/build_home.py            -> the live page
python3 tools/build_home.py --preview  -> /tmp/preview.html, showing the empty client spots
clients.json item: {"name","place","work","quote"}"""
import json,html,sys,pathlib,datetime
R=pathlib.Path(__file__).resolve().parent.parent; PRE='--preview' in sys.argv; e=html.escape
LOGO='<svg class="logo" viewBox="-1 3 161 139" aria-hidden="true" focusable="false"><g fill="none" stroke="{s}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M6 68 L79.5 10 L153 68"/><path d="M128 18 L128 48"/><path d="M18 60 L18 134 L55 134"/><path d="M141 60 L141 134 L104 134"/></g><g class="tkk" fill="#FF474F"><path fill-rule="evenodd" d="M52.0 64 a27.5 27.5 0 1 0 55.0 0 a27.5 27.5 0 1 0 -55.0 0 Z M66.5 64 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0 Z"/><path d="M71 86 L88 86 L88 132.5 A8.5 8.5 0 0 1 71 132.5 Z M87 104 L96.0 104 Q97.5 104 97.5 105.5 L97.5 111.0 Q97.5 112.5 96.0 112.5 L87 112.5 ZM87 122 L96.0 122 Q97.5 122 97.5 123.5 L97.5 129.0 Q97.5 130.5 96.0 130.5 L87 130.5 Z"/></g></svg>'
TICK='<svg class="tick" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10"/><path d="M5.6 10.4l2.9 2.9 5.9-6.2"/></svg>'
STAR='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L10 14.9l-5.2 2.7 1-5.8L1.600 7.700l5.800-.8z"/></svg>'
# key, for whom, slogan, offers, button, link, inside page, tag
SOON=' <span class="dv-tag dv-tag-s">Coming soon</span>'
DIV=[('Stays','For guests','Your keys are <em>waiting.</em>',['Places to stay on the Gold Coast and in Brisbane','Most properties are pet friendly','Book online'],'Find a stay','https://turnkeystays.com.au','/stays/',''),
('BnBs','For owners and hosts','Your BnB, made <em>turnkey.</em>',['One-on-one BnB consulting with Kyle','Pricing managed for you, every week','Listing upgrades and full Airbnb setup','*The First Key guide and Master Key program'],'Grow your BnB','https://turnkeybnbs.com.au','/bnbs/',''),
('Access','For key handovers','Your keys, <em>sorted.</em>',['Key safes at Tumble on Tedder, Main Beach','Open 5:30am to 10:30pm, 7 days','Monthly or yearly, for hosts, cleaners and spare keys'],'Pick your box','https://turnkeyaccess.com.au','/access/',''),
('Pro','For hosts setting up','Your BnB, turned <em>pro.</em>',['Products guests notice the moment they walk in','Starter bundles for new listings','Downloadable host templates'],'Get launch updates','/pro/#notify','/pro/','Coming soon'),
('Services','For TurnKey guests','Extras for your stay, <em>sorted.</em>',['Your fridge stocked before you arrive','Extras booked for your exact stay','Help before, during and after'],'Get launch updates','/services/#notify','/services/','Coming soon'),
('BnBs Marketplace','For hosts and owners','Your next BnB <em>starts here.</em>',['One place to find your next BnB'],'Ask to be told first','mailto:kyle@turnkeybnbs.com.au?subject=TurnKey%20BnBs%20Marketplace%20launch%20updates','','Coming soon')]
def card(d):
    k,who,sl,of,btn,url,page,tag=d; ext=' rel="noopener"' if url.startswith('http') else ''
    pic='<div class="dv-pic"><picture><img src="/img/gold-coast-sunset.webp" width="1100" height="792" alt="Gold Coast skyline and beach at sunset" loading="lazy" decoding="async"></picture></div>' if k=='Stays' else ''
    return f'''<article class="dv{' dv-lead' if pic else ' dv-soon' if tag else ''}" id="{k.lower().replace(' ','-')}">{pic}<div class="dv-in">
<div class="dv-top">{f'<span class="dv-tag">{tag}</span>' if tag else ''}<h3 class="dv-name">{LOGO.format(s='#222222')}<span>TurnKey <b>{k}</b></span></h3></div>
<p class="dv-who">{who}</p><p class="dv-sl">{sl}</p>
<ul>{''.join(f'<li>{TICK}<span>{e(o.lstrip("*"))}{SOON if o[0]=="*" else ""}</span></li>' for o in of)}</ul>
<div class="dv-cta"><a class="btn{' ghost' if tag else ''}" href="{url}"{ext}>{btn}</a>{f'<a class="dv-more" href="{page}">More about {k}</a>' if page else ''}</div></div></article>'''
def rev(r):
    m=datetime.date.fromisoformat(r['date']+'-01').strftime('%B %Y'); t=' '.join(r['text'].split())
    return f'<li class="rv"><span class="rv-s" role="img" aria-label="5 out of 5 stars">{STAR*5}</span><blockquote>{e(t)}</blockquote><p><b>{e(r["name"])}</b><span>{e(r["area"])} · {m}</span></p></li>'
RV=[r for r in json.load(open(R/'data/reviews.json')) if len(r['text'])<=240 and r['rating']==5]
RV.sort(key=lambda r:len(r['text'])); h=len(RV)//2
A,B=sorted(RV[h:],key=lambda r:r['id']),sorted(RV[:h],key=lambda r:r['id'])
CL=json.load(open(R/'data/clients.json')); cl=''
def client(c): return f'<li class="cl"><blockquote>{e(c["quote"])}</blockquote><p><b>{e(c["name"])}</b><span>{e(c.get("place",""))}</span></p><p class="cl-w">{TICK}{e(c["work"])}</p></li>'
if CL or PRE:
    items=''.join(map(client,CL)) or ''.join(f'<li class="cl cl-e"><blockquote>{q}</blockquote><p><b>Client name</b><span>Suburb</span></p><p class="cl-w">{TICK}{w}</p></li>' for q,w in [('Their own words go here.','What you worked on together'),('A second client goes here.','What you worked on together'),('A third client goes here.','What you worked on together')])
    note='' if CL else '<p class="pv">Preview only. This section stays off the live site until you send me the first real quote.</p>'
    cl=f'<section class="sec cls" id="clients" aria-labelledby="cl-t"><div class="wrap"><div class="hd" data-reveal><span class="eyebrow">Consulting clients</span><h2 id="cl-t">In their <em>words.</em></h2><p>Hosts and owners who have worked one-on-one with Kyle.</p></div>{note}<ul class="clg" data-stagger>{items}</ul></div></section>'
t=(R/'tools/home.html').read_text()
for a,b in {'{{LOGO}}':LOGO.format(s='#222222'),'{{TICK}}':TICK,'{{DIVS}}':'\n'.join(map(card,DIV)),'{{ROW1}}':''.join(map(rev,A)),'{{ROW2}}':''.join(map(rev,B)),'{{CLIENTS}}':cl}.items(): t=t.replace(a,b)
assert '{{' not in t
out=pathlib.Path('/tmp/preview.html') if PRE else R/'public/index.html'; out.write_text(t); print(out,len(t),'reviews',len(RV),'clients',len(CL))
