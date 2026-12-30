#!/usr/bin/env python3
"""Writes news.json and status.json into OUTDIR. Run by .github/workflows/live-data.yml."""
import datetime as dt,email.utils,html,json,os,pathlib,re,sys,urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from data import AI,CRYPTO
FEEDS=[('MarkTechPost','https://www.marktechpost.com/feed/'),('TechCrunch','https://techcrunch.com/category/artificial-intelligence/feed/'),
('MIT Technology Review','https://www.technologyreview.com/topic/artificial-intelligence/feed'),('The Decoder','https://the-decoder.com/feed/'),
('Ars Technica','https://arstechnica.com/ai/feed/'),('The Verge','https://www.theverge.com/rss/ai-artificial-intelligence/index.xml'),
('Simon Willison','https://simonwillison.net/atom/entries/'),('Hugging Face','https://huggingface.co/blog/feed.xml'),
('OpenAI','https://openai.com/news/rss.xml'),('Google','https://blog.google/technology/ai/rss/')]
AGENT=re.compile(r"\b(agents?|agentic|multi-?agent|copilot|mcp|model context protocol|tool (use|calling)|computer use|browser use|coding (assistants?|tools?)|claude code|cowork|codex|cursor|opencode|openclaw|hermes|openhands|langchain|langgraph|langflow|n8n|swarms?|guardrails?|prompt injection|a2a|x402|vibe[- ]cod(e|ing))\b",re.I)
NOW=dt.datetime.now(dt.timezone.utc)
def get(u,h={}):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; feed reader)','Accept':'*/*',**h})
    with urllib.request.urlopen(r,timeout=25) as f: return f.read(8_000_000)
def plain(s,n):
    s=re.sub(r'<(script|style)\b.*?</\1>',' ',html.unescape(s or ''),flags=re.S|re.I)
    s=' '.join(html.unescape(re.sub(r'<[^>]*>',' ',s)).split())
    s=re.sub(r'\s*(The post .* appeared first on .*|Read (the )?full (story|article).*)$','',s)
    s=re.sub(r'\s+([.,;:!?])',r'\1',s)
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0].rstrip('.,;:')+'…'
def when(s):
    try: d=email.utils.parsedate_to_datetime(s)
    except Exception: d=dt.datetime.fromisoformat(s.strip().replace('Z','+00:00'))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
def feed(f):
    try:
        out=[]
        for it in ET.fromstring(get(f[1])).iter():
            if it.tag.split('}')[-1] not in ('item','entry'): continue
            v={}
            for c in it:
                k=c.tag.split('}')[-1]
                if k=='link' and c.get('href'):
                    if c.get('rel','alternate')=='alternate': v['link']=c.get('href')
                elif c.text and k not in v: v[k]=c.text
            try: d=when(v.get('pubDate') or v.get('published') or v.get('updated'))
            except Exception: continue
            u=(v.get('link') or '').strip()
            if not re.match(r'https?://',u) or not v.get('title') or not NOW-dt.timedelta(days=21)<d<=NOW+dt.timedelta(hours=1): continue
            t=plain(v['title'],200); x=plain(v.get('description') or v.get('summary') or v.get('content'),220)
            out.append({'title':t,'url':u,'source':f[0],'date':d.astimezone(dt.timezone.utc).isoformat(timespec='seconds'),'text':'' if x==t else x,'agent':bool(AGENT.search(t+' '+x))})
        return f[0],out[:40],None
    except Exception as e: return f[0],[],repr(e)
def repo(r):
    h={'Accept':'application/vnd.github+json'}
    if os.environ.get('GITHUB_TOKEN'): h['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    try:
        a=json.loads(get('https://api.github.com/repos/'+r,h)); c=json.loads(get(f'https://api.github.com/repos/{r}/commits?per_page=1',h))
        return r,{'date':c[0]['commit']['committer']['date'],'archived':a['archived']}
    except Exception as e: print('repo failed',r,e); return r,None
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
repos=sorted({t[9] for c in AI+CRYPTO for t in c[6] if t[9]})
with ThreadPoolExecutor(6) as p: F=list(p.map(feed,FEEDS)); S=dict(p.map(repo,repos))
for n,i,e in F: print(f'{n:24}{len(i):4}',e or '')
seen=set(); items=[]
for i in sorted((x for f in F for x in f[1]),key=lambda x:x['date'],reverse=True):
    k=re.sub(r'\W+','',i['title'].lower())
    if k not in seen and i['url'] not in seen: seen|={k,i['url']}; items.append(i)
S={k:v for k,v in S.items() if v}
print(len(items),'stories,',sum(i['agent'] for i in items),'on agents;',len(S),'of',len(repos),'repos')
if len(items)<20 or len(S)<len(repos)//2: sys.exit('too little data: keeping the last good files')
U=NOW.isoformat(timespec='seconds')
(out/'news.json').write_text(json.dumps({'updated':U,'sources':[f[0] for f in F if not f[2]],'failed':[f[0] for f in F if f[2]],'items':items[:200]},ensure_ascii=False))
(out/'status.json').write_text(json.dumps({'updated':U,'repos':S}))
