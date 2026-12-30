#!/usr/bin/env python3
"""Rebuilds index.html and crypto-agents.html from data.py. Run from anywhere, then commit the output."""
import html,json,pathlib,re,sys
B=pathlib.Path(__file__).parent; R=B.parent; sys.path.insert(0,str(B))
from data import AI,CRYPTO,OWN,CHECKED
V='4'
d,m,y=CHECKED.split(); SHORT=f'{d} {m[:3]} {y}'
E=html.escape
I={ # one stroke icon per category, 24x24
'phone':'<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
'monitor':'<rect x="2.5" y="4" width="19" height="12.5" rx="2"/><path d="M8.5 20.5h7M12 16.5v4"/>',
'robot':'<rect x="4" y="8" width="16" height="11.5" rx="3"/><path d="M12 8V4M9 13v1.5M15 13v1.5M1.8 12.5v3M22.2 12.5v3"/><circle cx="12" cy="3" r="1"/>',
'chip':'<rect x="6" y="6" width="12" height="12" rx="2.5"/><path d="M10 10h4v4h-4zM9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
'search':'<circle cx="10.5" cy="10.5" r="7"/><path d="M15.8 15.8l5.7 5.7M7.5 10.5h6M10.5 7.5v6"/>',
'flow':'<rect x="2.5" y="3" width="7" height="6" rx="1.5"/><rect x="14.5" y="15" width="7" height="6" rx="1.5"/><path d="M9.500 6H15a3 3 0 0 1 3 3v6M15.800 12.700L18 15l2.200-2.300"/>',
'code':'<path d="M8 6l-6 6 6 6M16 6l6 6-6 6M13.500 4l-3 16"/>',
'terminal':'<rect x="2.500" y="4" width="19" height="16" rx="2.500"/><path d="M6.500 9l3.500 3-3.500 3M12.500 15.500h5"/>',
'image':'<rect x="2.500" y="4" width="19" height="16" rx="2.500"/><circle cx="8.500" cy="9.500" r="1.800"/><path d="M3 17.500l5.500-4.500 3.500 3 4-4.500 5.500 5.500"/>',
'video':'<rect x="2.500" y="5.500" width="13" height="13" rx="2.500"/><path d="M15.500 10.500l6-3.500v10l-6-3.500z"/>',
'mic':'<rect x="8.500" y="2.500" width="7" height="12" rx="3.500"/><path d="M4.500 11.500a7.500 7.500 0 0 0 15 0M12 19v2.800"/>',
'blocks':'<path d="M12 2.500l5 2.800v5.400l-5 2.800-5-2.800V5.300zM7 11.500l5 2.800v5.200l-5 2.500-5-2.800v-5zM17 11.500l5 2.700v5l-5 2.800-5-2.500"/>',
'wallet':'<path d="M18.500 7V4.500a1.500 1.500 0 0 0-1.900-1.400L4 6.500A2 2 0 0 0 2.500 8.400V18A2.500 2.500 0 0 0 5 20.500h14a2.500 2.500 0 0 0 2.500-2.500V9.500A2.500 2.500 0 0 0 19 7H4"/><path d="M16.500 13.800h1"/>',
'chart':'<path d="M3 3v18h18M8 16v-4M8 9V7M13 14V9M13 6V4M18 11V7"/><path d="M6.500 9h3v3h-3zM11.500 6h3v3h-3zM16.500 7h3v4h-3z"/>',
'swap':'<path d="M4 8.500h15M15 4.500l4 4-4 4M20 15.500H5M9 11.500l-4 4 4 4"/>',
'shield':'<path d="M12 2.500l8 3v6c0 5-3.500 8.500-8 10-4.500-1.500-8-5-8-10v-6zM8.500 12l2.500 2.500 4.500-5"/>',
'bridge':'<path d="M2 18h20M5 18V6M19 18V6M5 7c2 5.500 12 5.500 14 0M2 10.500L5 7M22 10.500L19 7M9 11v7M12 11.500V18M15 11v7"/>',
'graph':'<circle cx="5" cy="17" r="2.500"/><circle cx="11" cy="7" r="2.500"/><circle cx="19" cy="14" r="2.500"/><path d="M6.300 14.900l3.500-5.700M13 8.700l4.100 3.700M7.500 16.700l9-2.200"/>',
'coin':'<circle cx="12" cy="12" r="9"/><path d="M15 8.800c-.7-1-1.800-1.300-3-1.300-1.700 0-3 .8-3 2.200 0 3 6 1.500 6 4.600 0 1.400-1.300 2.200-3 2.200-1.300 0-2.500-.5-3.200-1.500M12 5.800v1.700M12 16.500v1.700"/>'}
svg=lambda k,c='ic':f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>'
CLOUD='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 19a4.500 4.500 0 0 1-.500-9A6 6 0 0 1 18 9.500 4.800 4.800 0 0 1 17.500 19z"/></svg>'
DEV='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4.500" width="18" height="12" rx="2"/><path d="M8 20h8"/></svg>'
RUNS={'cloud':(CLOUD,'Cloud'),'local':(DEV,'Your device'),'both':(DEV+CLOUD,'Your device or cloud')}
WARN='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.500L22 20.500H2zM12 10v5M12 17.600v.4"/></svg>'
def tabs(cur):
    T=[('/','AI Tools',''),('crypto-agents.html','Crypto x Agents','gold'),('news.html','News','violet'),('kilo-code.html','Setup Guide',''),('https://audit.wick.pics','Vibe Audit','green')]
    return '<nav class="tabs" aria-label="Pages">'+''.join(f'<a class="{c}" href="{u}"'+(' aria-current="page"' if u==cur else '')+(' target="_blank" rel="noopener noreferrer"' if u.startswith('http') else '')+f'>{n}</a>' for u,n,c in T)+'</nav>'
CSP='<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; img-src \'self\' data:; style-src \'self\' \'unsafe-inline\'; script-src \'self\'; connect-src \'self\' https://raw.githubusercontent.com; object-src \'none\'; base-uri \'none\'; form-action \'none\'">'
def head(title,desc,url,og,extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    {CSP}
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{E(title)}</title>
    <meta name="description" content="{E(desc)}">
    <meta name="author" content="Green Wick AI">
    <meta name="robots" content="index, follow">
    <meta name="theme-color" content="#060b06">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="aitools.wick.pics">
    <meta property="og:title" content="{E(title)}">
    <meta property="og:description" content="{E(desc)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="https://aitools.wick.pics/{og}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:image" content="https://aitools.wick.pics/{og}">
    <link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2">
    <link rel="preload" href="/fonts/orbitron.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="/fonts/spacemono-400.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="style.css?v={V}">
{extra}</head>
<body>
'''
def card(c):
    lg,url,label,name,desc,pay,free,oss,runs,gh,note,nu=c
    ic,rt=RUNS[runs]; host=re.sub(r'^www\.','',url.split('/')[2])
    if note: note=f'<p class="note">{WARN}<span>{E(note,False)}'+(f' <a href="{nu}" target="_blank" rel="noopener noreferrer" aria-label="Source for the {E(name)} warning">Source</a>' if nu else '')+'</span></p>'
    return f'''                <article class="tool-box" data-free="{free}" data-oss="{oss}" data-local="{int(runs!='cloud')}"{f' data-gh="{gh}"' if gh else ''}>
                    <div class="top"><img src="logos/{lg}.webp" width="48" height="48" alt="" decoding="async"><p class="category-label">{E(label)}</p></div>
                    <h3><a href="{url}" target="_blank" rel="noopener noreferrer">{E(name)}</a></h3>
                    <p class="what">{E(desc,False)}</p>
                    <div class="heads-up">{note}</div>
                    <p class="payment">{E(pay)}</p>
                    <p class="location">{ic}{rt}</p>
                    <p class="foot"><span class="fresh">Checked {SHORT}</span><span class="host">{host}</span></p>
                </article>
'''
def own(rows):
    return ''.join(f'''                <li class="own" data-free="{int(not p.startswith('From'))}" data-oss="0" data-local="0"><a href="{u}" target="_blank" rel="noopener noreferrer">{svg(i)}<span><strong>{E(n)}</strong>{E(d,False)} <em>{E(p)}</em></span></a></li>
''' for i,u,n,d,p in rows)
def page(cats,cur,h1,lead,hd,legal,bar,donate,link,mine=()):
    n=sum(len(c[6]) for c in cats); al=[t for c in cats for t in c[6]]; n+=len(mine); nf=sum(t[6] for t in al)+sum(not o[4].startswith('From') for o in mine)
    out=(hd.replace('<body>','<body class="gold-page">') if mine else hd)+bar+f'''    <div class="container">
        {tabs(cur)}
        <header class="hero">
            <div class="hero-text">
                <h1>{h1}</h1>
                <p>{lead}</p>
                <p class="checked">{n} tools in {len(cats)+bool(mine)} categories, all checked on {CHECKED.replace(' ','&nbsp;')}.</p>
            </div>
            <div class="globe" aria-hidden="true"><canvas id="globe"></canvas></div>
        </header>
        <div class="finder" role="search">
            <label class="search">{svg('search')}<input id="q" type="search" placeholder="Search tools" aria-label="Search tools" autocomplete="off" spellcheck="false"></label>
            <div class="filters">
                <button type="button" data-f="free" aria-pressed="false">Free to start <b>{nf}</b></button>
                <button type="button" data-f="oss" aria-pressed="false">Open source <b>{sum(t[7] for t in al)}</b></button>
                <button type="button" data-f="local" aria-pressed="false">Runs on your device <b>{sum(t[8]!='cloud' for t in al)}</b></button>
            </div>
            <p id="count" role="status"></p>
        </div>
        <nav class="cats" aria-label="Categories">
'''+''.join(f'            <a href="#{c[0]}" style="--c:{c[4]}">{svg(c[1])}{E(c[3])}</a>\n' for c in cats)+(f'            <a href="#green-wick" style="--c:#7dff4a">{svg("blocks")}Our Builds</a>\n' if mine else '')+'        </nav>\n'
    for sid,ic,name,short,col,desc,tools in cats:
        assert len(tools) in (3,4,6) and desc,sid
        out+=f'''
        <section class="category" id="{sid}" style="--c:{col}" data-name="{E(short)}">
            <h2>{svg(ic)}{E(name)}</h2>
            <p class="desc">{E(desc,False)}</p>
'''+(link.get(sid,''))+'            <div class="tools-grid">\n'+''.join(map(card,tools))+'            </div>\n        </section>\n'
    if mine: out+=f'''
        <section class="category" id="green-wick" style="--c:#7dff4a" data-name="Our Builds">
            <h2>{svg("blocks")}Built by Green Wick AI</h2>
            <p class="desc">More of our own work for people and agents who live on-chain.</p>
            <ul class="next">
{own(mine)}            </ul>
        </section>
'''
    return out+f'''
        <p id="none" hidden>Nothing here matches that. <button type="button" id="clear">Show all {n} tools</button></p>

{donate}    </div>
{legal}
    <script src="app.js?v={V}" defer></script>
</body>
</html>
'''
def bits(f):
    t=(R/f).read_text()
    return re.search(r'[^\n]*<!-- wick-bar -->.*?<!-- /wick-bar -->\n',t,re.S).group(0),re.search(r'<footer id="wk-legal".*?</footer>',t,re.S).group(0)
ld='''    <script type="application/ld+json">
    '''+json.dumps({"@context":"https://schema.org","@type":"ItemList","name":"AI Tools","publisher":{"@type":"Organization","name":"Green Wick AI"},"itemListElement":[{"@type":"ListItem","position":i+1,"name":t[3],"url":t[1]} for i,t in enumerate(t for c in AI for t in c[6])]})+'''
    </script>
'''
ADDR='0x2b716DC60D561EEDC7e1849D3B3e4DdC4271dc52'
donate=f'''        <footer class="donation">
            <p>If you found this useful, EVM donations welcome at:</p>
            <p class="addr"><span id="addr">{ADDR}</span> <button type="button" id="copy">Copy address</button></p>
        </footer>
'''
guide='''            <p class="link-box"><a href="kilo-code.html" class="guide-link">Set up a free AI coding agent, step by step</a></p>
'''
if __name__=='__main__':
    bar,legal=bits('index.html')
    (R/'index.html').write_text(page(AI,'/','AI Tools','The best, the best free, and the most private AI tool for every job. Dead ones get pulled, risky ones get a warning.',head('AI Tools: the best, free and private picks','Three hand-checked AI tools for every job: the best, the best free one, and one that runs on your own device. With security warnings and live update dates.','https://aitools.wick.pics/','og.png?v=3',ld),legal,bar,donate,{'code-generation':guide}))
    bar,legal=bits('crypto-agents.html')
    d2='''        <footer class="donation">
            <p>Curated by Green Wick AI. We also make some of the tools on this page. <a href="/">Back to AI Tools</a></p>
        </footer>
'''
    (R/'crypto-agents.html').write_text(page(CRYPTO,'crypto-agents.html','Crypto x Agents','What an AI agent needs to trade, pay and operate on-chain: wallets, data, safety checks, bridges, compute and payments.',head('Crypto x Agents: tools for AI agents on-chain','Hand-checked tools for building AI agents that trade, pay and use DeFi: wallets, market data, safety checks, bridges, compute and payments.','https://aitools.wick.pics/crypto-agents.html','og-crypto.png?v=1'),legal,bar,d2,{},OWN))
    for f in ('news.html','kilo-code.html','roocode.html'): # hand-written pages: only keep their asset versions in step
        p=R/f; p.write_text(re.sub(r'(style\.css|app\.js)(\?v=\w+)?"',rf'\1?v={V}"',p.read_text()))
