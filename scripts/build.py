import base64,json,os,sys,textwrap,urllib.request as U,xml.dom.minidom as X
from html import escape
def get(u):
    try:
        h={'User-Agent':'profile'}
        if 'api.github' in u and os.getenv('GH_TOKEN'): h['Authorization']='Bearer '+os.environ['GH_TOKEN']
        return U.urlopen(U.Request(u,headers=h),timeout=30).read()
    except Exception as e: print('skip',u,e)
def uri(b):
    if not b: return None
    t='image/png' if b[:4]==b'\x89PNG' else 'image/jpeg' if b[:2]==b'\xff\xd8' else 'image/gif' if b[:3]==b'GIF' else 'image/svg+xml' if b'<svg' in b[:300] else None
    return t and f'data:{t};base64,'+base64.b64encode(b).decode()
def shot(n,u):
    for p in(f'assets/shots/{n}.png',f'assets/shots/{n}.jpg'):
        if os.path.exists(p): return uri(open(p,'rb').read())
    return uri(get(u)) if u else None
def icon(i):
    p=f'assets/icons/{i}.svg'
    return uri(open(p,'rb').read() if os.path.exists(p) else get(f'https://skillicons.dev/icons?i={i}&theme=dark'))
SER="Georgia,'Times New Roman',serif"; SAN="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
def T(x,y,s,size=22,fill='#F8F0F3',f=SAN,extra=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size*.72:.1f}" fill="{fill}" {extra}>{escape(s)}</text>'
def para(x,y,s,w=56,size=22,fill='#E5B5C7'): return ''.join(T(x,y+i*int(size*1.1),l,size,fill) for i,l in enumerate(textwrap.wrap(s,int(w*1.3))))
CSS='''.a{animation:a 11s ease-in-out infinite alternate}.b{animation:a 15s ease-in-out -6s infinite alternate-reverse}@keyframes a{from{transform:translate(-60px,-20px)}to{transform:translate(90px,35px)}}
.c{stroke-dasharray:140 860;animation:c 6s linear infinite}@keyframes c{to{stroke-dashoffset:-1000}}.f{stroke-dasharray:5 11;animation:f 1.2s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}
.u{animation:u 7s linear infinite}@keyframes u{0%{transform:translateY(20px);opacity:0}30%{opacity:1}100%{transform:translateY(-90px);opacity:0}}.p{animation:p 2.8s ease-in-out infinite}@keyframes p{50%{opacity:.35}}
.m{animation:m 30s linear infinite}@keyframes m{to{transform:translateX(-1000px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''
def svg(name,w,h,label,body,frame=True):
    stars=''.join(f'<circle class="u" style="animation-delay:-{i*.9:.1f}s" cx="{(i*137+40)%w}" cy="{h-(i*53)%max(h-40,1)}" r="1.8" fill="#E5B5C7"/>' for i in range(8))
    edge=f'<rect x="10" y="8" width="{w-20}" height="{h-16}" rx="20" fill="#190B12" fill-opacity=".72" stroke="#701A3D"/><rect class="c" pathLength="1000" x="10" y="8" width="{w-20}" height="{h-16}" rx="20" fill="none" stroke="#E5B5C7" stroke-width="2.5"/>' if frame else ''
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}"><style>{CSS}</style><defs><radialGradient id="g"><stop stop-color="#701A3D" stop-opacity=".75"/><stop offset="1" stop-color="#701A3D" stop-opacity="0"/></radialGradient></defs><rect width="{w}" height="{h}" fill="#10070C"/><ellipse class="a" cx="{w*.2}" cy="{h*.25}" rx="{w*.4}" ry="{min(h*.6,260)}" fill="url(#g)"/><ellipse class="b" cx="{w*.8}" cy="{h*.8}" rx="{w*.35}" ry="{min(h*.5,220)}" fill="url(#g)"/>{stars}{edge}{body}</svg>'
    X.parseString(s); open(f'assets/{name}.svg','w').write(s)

# hero
DEV="""<circle cx="560" cy="150" r="118" fill="#451126" opacity=".75"/>
<g fill="none" stroke="#C77B9B" stroke-opacity=".5"><ellipse cx="560" cy="150" rx="148" ry="54" transform="rotate(-18 560 150)"/><circle cx="560" cy="150" r="132" stroke-dasharray="2 9"/></g>
<path d="M508 118C500 40 624 38 614 120C614 170 640 196 628 226C600 232 590 196 594 160L520 170Z" fill="#1d0a12"/>
<path d="M478 262C480 205 515 188 542 184H578C608 190 642 208 644 262Z" fill="#701A3D"/>
<path d="M546 160h28v30q-14 16-28 0Z" fill="#c98f77"/><ellipse cx="560" cy="124" rx="39" ry="47" fill="#e3ab90"/>
<path d="M519 124C512 66 608 62 601 122C585 112 574 96 572 84C560 104 540 113 519 124Z" fill="#1d0a12"/>
<g fill="none" stroke="#2a101c" stroke-width="2.5"><rect x="531" y="118" width="24" height="17" rx="7"/><rect x="565" y="118" width="24" height="17" rx="7"/><path d="M555 124h10"/></g>
<g fill="#2a101c"><circle class="p" cx="543" cy="126" r="2.8"/><circle class="p" cx="577" cy="126" r="2.8"/></g>
<path d="M549 150q11 8 22 0" fill="none" stroke="#8c3f4f" stroke-width="3" stroke-linecap="round"/>
<g fill="#E5B5C7"><circle cx="521" cy="145" r="4"/><circle cx="599" cy="145" r="4"/></g>
<path d="M498 194h124l-10 68H508Z" fill="#2a101c" stroke="#E5B5C7" stroke-width="1.5"/>
<text class="p" x="560" y="236" text-anchor="middle" font-family="monospace" font-size="22" fill="#E5B5C7">&lt;/&gt;</text>
<path d="M440 263H680" stroke="#C77B9B" stroke-width="4" stroke-linecap="round"/>
<path d="M650 236h22v18q-11 10-22 0ZM672 240q12 4 0 12" fill="#C77B9B"/><path class="f" d="M657 230q-7-9 0-18M667 230q-7-9 0-18" fill="none" stroke="#E5B5C7"/>
<g transform="translate(408 62)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" dur="5s" repeatCount="indefinite"/><rect width="86" height="58" rx="9" fill="#10070C" stroke="#C77B9B"/><path class="f" d="M12 18h44M22 31h50M22 44h30" stroke="#E5B5C7" stroke-width="3"/></g></g>
<g transform="translate(624 40)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 9;0 0" dur="6s" repeatCount="indefinite"/><rect width="70" height="54" rx="9" fill="#10070C" stroke="#C77B9B"/><path class="f" d="M16 38L32 18L46 32L56 14" fill="none" stroke="#E5B5C7" stroke-width="2"/><g fill="#F8F0F3"><circle cx="16" cy="38" r="3.5"/><circle cx="32" cy="18" r="3.5"/><circle cx="46" cy="32" r="3.5"/><circle cx="56" cy="14" r="3.5"/></g></g></g>"""
sheen='<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" x2="360" spreadMethod="reflect"><stop stop-color="#F8F0F3"/><stop offset=".5" stop-color="#C77B9B"/><stop offset="1" stop-color="#F8F0F3"/><animateTransform attributeName="gradientTransform" type="translate" from="0" to="720" dur="6s" repeatCount="indefinite"/></linearGradient>'
svg('hero',720,300,'Jidnyasa Patil, AI/ML and full-stack developer. I build AI that shows its work.',sheen+DEV
 +T(40,108,'Jidnyasa',80,'url(#s)',SER)+T(40,168,'Patil',80,'url(#s)',SER)+T(42,207,'I build AI that shows its work.',27,'#E5B5C7',SER,'font-style="italic"')
 +T(42,240,'AI/ML developer, full-stack engineer, creative technologist',17)+para(42,264,'Deep learning, retrieval and LLM features, shipped as products people can question.',40,16),False)

words='Python  TypeScript  React  FastAPI  TensorFlow  OpenCV  Qdrant  Neo4j  Gemini  Groq  Node.js  MongoDB  AWS'
def head(n,title,sub): svg(n,720,130,title+'. '+sub,T(34,70,title,46,f=SER)+T(36,106,sub,20,'#C77B9B')+'<path class="f" d="M36 122H684" stroke="#C77B9B"/>',False)
head('h-work','Selected work','Three systems, from input to explanation')

def flow(steps):
    o=''
    for i,s in enumerate(steps):
        x=38+i*170
        if i<3: o+=f'<path class="f" d="M{x+134} 140h36" stroke="#E5B5C7" stroke-width="3"/>'
        o+=f'<rect class="p" style="animation-delay:{i*.5}s" x="{x}" y="98" width="134" height="84" rx="14" fill="#451126" stroke="#C77B9B"/>'+''.join(T(x+67,135+j*24,w,19,extra='text-anchor="middle"') for j,w in enumerate(s.split('|')))
    return o
def wide(n,title,tag,desc,tech,img):
    svg(n,720,290,f'{title}. {tag} {desc} Built with {tech}.',f'<clipPath id="k"><rect x="26" y="40" width="380" height="200" rx="10"/></clipPath><image href="{img}" x="26" y="40" width="380" height="200" preserveAspectRatio="xMidYMid slice" clip-path="url(#k)"/>'+T(424,62,title,32,f=SER)+T(424,86,tag,18,'#C77B9B',SER,'font-style="italic"')+para(424,116,desc,30,17)+para(424,240,tech,32,15,'#F8F0F3'))
def half(n,title,tag,desc,tech,img):
    svg(n,360,400,f'{title}. {tag} {desc} Built with {tech}.',f'<clipPath id="k"><rect x="24" y="24" width="312" height="175" rx="10"/></clipPath><image href="{img}" x="24" y="24" width="312" height="175" preserveAspectRatio="xMidYMid meet" clip-path="url(#k)"/>'+T(26,234,title,32,f=SER)+T(26,258,tag,16,'#C77B9B',SER,'font-style="italic"')+para(26,288,desc,32,17)+para(26,366,tech,34,15,'#F8F0F3'))
def card(n,title,tag,desc,tech,steps,img):
    top=f'<clipPath id="k"><rect x="28" y="26" width="664" height="320" rx="14"/></clipPath><rect x="28" y="26" width="664" height="320" rx="14" fill="#10070C"/>'
    top+=f'<image href="{img}" x="28" y="26" width="664" height="320" preserveAspectRatio="xMidYMid meet" clip-path="url(#k)"/>' if img else '<g transform="translate(0 46)">'+flow(steps)+'</g>'
    svg(n,720,640,f'{title}. {tag} {desc} Built with {tech}.',top+T(36,402,title,44,f=SER)+T(36,440,tag,23,'#C77B9B',SER,'font-style="italic"')+para(36,482,desc,60,21)+para(36,590,tech,62,20,'#F8F0F3'))
half('osteo','OsteoAI','Screening signals from a routine hand X-ray.','Joins X-ray features with patient metadata and uses Grad-CAM to show where the model looked. Assistive research, not diagnosis.','Python, TensorFlow, EfficientNetV2S, OpenCV, React',shot('osteo','https://d112y698adiu2z.cloudfront.net/photos/production/software_thumbnail_photos/004/666/167/datas/medium.jpg'))
half('pharma','PharmaGuard','From genetic variants to readable medication risk.','Parses VCF files, maps genes to phenotypes, classifies drug risk and writes clinical explanations with an LLM.','React, Node.js, Groq, LLMs, VCF',shot('pharma','https://github.com/user-attachments/assets/18f956b1-4f58-4420-a2fb-1a8ee507c9bd'))
wide('sakti','IP-SAKTI Sahayak','Answers with sources, or no answer.','Multilingual IP and regulatory guidance: hybrid retrieval, knowledge graph, citation checks, confidence scoring and expert escalation.','Python, FastAPI, React, Qdrant, Neo4j, MongoDB, Gemini',shot('ip-sakti',None))

def btn(n,label,w,ic=None):
    i=f'<image href="{ic}" x="{w/2-22}" y="14" width="44" height="44"/>' if ic else T(w/2,44,label,22,extra='text-anchor="middle" font-weight="600"')
    svg(n,w,72,label,f'<rect x="10" y="8" width="{w-20}" height="56" rx="14" fill="#451126" stroke="#C77B9B"/><rect class="c" pathLength="1000" x="10" y="8" width="{w-20}" height="56" rx="14" fill="none" stroke="#F8F0F3" stroke-width="2"/>'+i,False)
def mini(n,title,desc,tech): svg(n,360,280,f'{title}. {desc}',T(28,58,title,28,f=SER)+para(28,100,desc,29,19)+para(28,248,tech,34,16,'#C77B9B'))
mini('pharmasignal','PharmaSignal','Human-in-the-loop agent turning public pharma disclosures into reviewable signals.','FastAPI, React, Gemini, Tavily')
mini('glucotwin','GlucoTwin','Explainable glucose digital-twin research prototype, tested on synthetic data.','Python, forecasting, XAI')
mini('voicerag','Voice RAG','Ask aloud in Hindi, Tamil or English and get retrieval-grounded answers.','RAG, speech, Hugging Face')
mini('threat','Threat Detection','Anomaly classification and monitoring for network traffic.','Python, machine learning')

# open source
count='665'
r=get('https://api.github.com/search/issues?q=author:Jidnyasa-P+is:pr+is:merged+-user:Jidnyasa-P&per_page=1')
if r: count=str(json.loads(r)['total_count'])
svg('oss',720,250,f'Open source: {count} merged pull requests in other people\'s repositories. SSoC 25 and ECSoC 26.',
 T(360,56,'Open source',44,f=SER,extra='text-anchor="middle"')+T(360,154,count,124,'#F8F0F3',SER,'text-anchor="middle"')+T(360,190,'merged pull requests in other people’s repositories',21,'#E5B5C7',extra='text-anchor="middle"')+T(360,220,'SSoC ’25 and ECSoC ’26 participant',18,'#C77B9B',extra='text-anchor="middle"'))
def pr(n,big,unit,name,desc): svg(n,720,150,f'{name}: {big} {unit}. {desc}',T(40,82,big,64 if len(big)<4 else 46,'#E5B5C7',SER)+T(42,108,unit,17,'#C77B9B')+'<path d="M166 30V120" stroke="#701A3D"/>'+T(192,50,name,27,f=SER)+para(192,78,desc,50,18)+T(192,128,'Open the pull requests',15,'#C77B9B',extra='text-decoration="underline"'))
pr('yuva','15','merged PRs','YuvaHub','Made scheduled jobs safer: atomic reminders, idempotent digests, no overlapping runs, bounded delivery.')
pr('atelier','#1658','merged','Contribution Atelier','Enforced unique usernames in GitHub authentication, closing an identity collision.')
pr('travel','#333','merged','TravellersMeet','Built a secure account-deletion workflow that gives users control of their data.')

xs=[120,360,600]
svg('wins',720,230,'9 hackathon wins: 3 national-level, 1 international',T(360,52,'Under a deadline',32,f=SER,extra='text-anchor="middle"')+'<rect class="p" x="490" y="68" width="200" height="134" rx="14" fill="#451126" stroke="#E5B5C7"/>'+''.join(T(x,140,n,72,f=SER,extra='text-anchor="middle"')+T(x,182,t,18,'#E5B5C7',extra='text-anchor="middle"') for x,n,t in zip(xs,'931',['hackathon wins','national-level','international'])))

rows=[('Languages','Python, TypeScript, JavaScript, C, C++, Java, SQL','py,ts,js,c,cpp,java'),('Product','HTML, CSS, React, Node.js, FastAPI','html,css,react,nodejs,fastapi'),('AI and data','TensorFlow, scikit-learn, OpenCV, NumPy, Pandas, Jupyter','tensorflow,sklearn,opencv'),('Cloud and tools','AWS, Firebase, MongoDB, Supabase, Git, GitHub','aws,firebase,mongodb,supabase,git,github')]
body=T(34,64,'Toolkit',40,f=SER)
for i,(k,v,ids) in enumerate(rows):
    y=92+i*112; im=icon(ids); n=len(ids.split(','))
    body+=T(36,y+10,k,21,'#C77B9B')+(f'<image href="{im}" x="36" y="{y+22}" width="{n*44}" height="38"/>' if im else '')+para(36,y+(82 if im else 40),v,62,19)
body+=f'<g class="m">{T(34,556,words,24,"#C77B9B",SER,"textLength=\'960\'")}{T(1034,556,words,24,"#C77B9B",SER,"textLength=\'960\'")}</g>'
svg('toolkit',720,580,'Toolkit: '+'; '.join(k+': '+v for k,v,_ in rows)+'. Retrieval and LLMs: Qdrant, Neo4j, Gemini, Groq, Tavily.',body)
head('h-graph','Commit trail','Public GitHub activity over the last 12 months, refreshed daily')
import datetime as D,math,random
def contrib():
    if os.getenv('FAKE'):
        random.seed(3);d=D.date(2026,12,14)-D.timedelta(364);return [(d+D.timedelta(i),random.choice([0,0,0,1,2,4,7,11])) for i in range(365)]
    r=get('https://github-contributions-api.jogruber.de/v4/Jidnyasa-P?y=last')
    try: return [(D.date.fromisoformat(x['date']),x['count']) for x in json.loads(r)['contributions']]
    except Exception: pass
    if os.getenv('GH_TOKEN'):
        q='{user(login:"Jidnyasa-P"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
        try:
            rq=U.Request('https://api.github.com/graphql',json.dumps({'query':q}).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'profile'})
            w=json.loads(U.urlopen(rq,timeout=30).read())['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
            return [(D.date.fromisoformat(x['date']),x['contributionCount']) for k in w for x in k['contributionDays']]
        except Exception as e: print('graphql',e)
def graph():
    d=contrib()
    if not d:
        if not os.path.exists('assets/graph.svg'): svg('graph',720,150,'Contribution graph, waiting for first workflow run',T(360,82,'Your real contribution graph appears after the first workflow run.',22,'#E5B5C7',extra='text-anchor="middle"'))
        return
    d.sort(); first=d[0][0]; off=(first.weekday()+1)%7; n=(len(d)+off+6)//7; pitch=(720-50-30)/n; c=pitch-2.6
    cols=['#2b1420','#5a1d3a','#8a2a57','#C77B9B','#F8F0F3']; m=max(max(x[1] for x in d),1); tot=sum(x[1] for x in d)
    lv=lambda v:0 if v==0 else min(4,math.ceil(4*v/m))
    wk={}
    for k,(dt,v) in enumerate(d):
        w,r=divmod(k+off,7); wk.setdefault(w,'')
        wk[w]+=f'<rect x="{50+w*pitch:.1f}" y="{100+r*pitch:.1f}" width="{c:.1f}" height="{c:.1f}" rx="2.4" fill="{cols[lv(v)]}"/>'
    g=''.join(f'<g class="w" style="animation-delay:{w*.09:.2f}s">{x}</g>' for w,x in wk.items())
    lab='';last=-9
    for k,(dt,v) in enumerate(d):
        w=(k+off)//7
        if dt.day<=7 and (k==0 or d[k-1][0].month!=dt.month) and w-last>=3 and w<n-2: lab+=T(50+w*pitch,92,dt.strftime('%b'),15,'#E5B5C7'); last=w
    days=''.join(T(8,100+r*pitch+c-1,t,14,'#C77B9B') for r,t in((1,'Mon'),(3,'Wed'),(5,'Fri')))
    leg=T(50,222,'Less',14,'#C77B9B')+''.join(f'<rect x="{82+i*17}" y="{210}" width="12" height="12" rx="2.4" fill="{cl}"/>' for i,cl in enumerate(cols))+T(176,222,'More',14,'#C77B9B')
    rng=f"{d[0][0]:%b %Y} to {d[-1][0]:%b %Y}"
    svg('graph',720,250,f'GitHub contribution graph: {tot} contributions from {rng}',f'<style>.w{{animation:w 7s ease-in-out infinite}}@keyframes w{{50%{{opacity:.55}}}}</style>'+T(34,52,f'{tot:,} contributions',34,f=SER)+T(686,48,rng,17,'#E5B5C7',extra='text-anchor="end"')+lab+days+g+leg+T(686,222,'Public activity, straight from GitHub',14,'#C77B9B',extra='text-anchor="end"'))
graph()
# finale
random.seed(7); pts=[(40+i*40+random.randint(-10,10),330+random.randint(-22,22)) for i in range(18)]
net=''.join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#C77B9B" stroke-opacity=".35"/>' for a,b in zip(pts,pts[1:]))+''.join(f'<path d="M{pts[i][0]} {pts[i][1]}L{pts[i+3][0]} {pts[i+3][1]}" stroke="#701A3D" stroke-opacity=".6"/>' for i in range(0,15,2))
nd=''.join(f'<circle class="p" style="animation-delay:{i*.23:.2f}s" cx="{x}" cy="{y}" r="{4 if i%4==0 else 2.6}" fill="#E5B5C7"/>' for i,(x,y) in enumerate(pts))
sg='<linearGradient id="fs" gradientUnits="userSpaceOnUse" x1="0" x2="360" spreadMethod="reflect"><stop stop-color="#F8F0F3"/><stop offset=".5" stop-color="#C77B9B"/><stop offset="1" stop-color="#F8F0F3"/><animateTransform attributeName="gradientTransform" type="translate" from="0" to="720" dur="6s" repeatCount="indefinite"/></linearGradient>'
sig='<path pathLength="1000" class="c" d="M40 262C90 232 120 292 170 262S250 232 300 262S380 292 430 262S520 236 560 262S640 280 680 258" fill="none" stroke="#F8F0F3" stroke-width="2.4"/><path d="M40 262C90 232 120 292 170 262S250 232 300 262S380 292 430 262S520 236 560 262S640 280 680 258" fill="none" stroke="#701A3D" stroke-width="1.5"/>'
svg('footer',720,400,'Make it work. Then make it explain itself. Jidnyasa Patil.',sg+net+nd+sig
 +T(360,70,'LET’S BUILD',17,'#C77B9B',extra='text-anchor="middle" letter-spacing="6"')
 +T(360,142,'Make it work.',72,'url(#fs)',SER,'text-anchor="middle"')+T(360,214,'Then make it explain itself.',72,'url(#fs)',SER,'text-anchor="middle" font-style="italic"')
 +T(360,372,'Jidnyasa Patil  ·  AI/ML and full-stack developer',16,'#E5B5C7',extra='text-anchor="middle"'))
if not os.path.exists('assets/snake.svg'): svg('snake',720,150,'Contribution snake, waiting for first workflow run',T(360,82,'The snake wakes up after the first workflow run.',22,'#E5B5C7',extra='text-anchor="middle"'))

G='https://github.com/';ME=G+'Jidnyasa-P/'
def img(n,w='100%',alt=None):
    a=alt or X.parse(f'assets/{n}.svg').documentElement.getAttribute('aria-label')
    return f'<img src="assets/{n}.svg" width="{w}" align="top" alt="{escape(a)}">'
def A(u,n,w='100%'): return f'<a href="{u}">{img(n,w)}</a>'
def bar(key,items):
    n=len(items);out=''
    for j,(label,u,ic) in enumerate(items):
        btn(f'b-{key}-{j}',label,720//n,icon(ic) if ic else None); out+=A(u,f'b-{key}-{j}',{2:'50%',3:'33.3%',4:'25%',6:'16.6%'}[n])
    return out
def bar6(groups):
    out=''
    for key,items in groups:
        for j,(label,u) in enumerate(items):
            btn(f'b-{key}-{j}',label,120); out+=A(u,f'b-{key}-{j}','16.6%')
    return out
social=bar('s',[('GitHub',ME[:-1],'github'),('LinkedIn','https://www.linkedin.com/in/jidnyasa-patil-02a668344','linkedin'),('Email','mailto:jidnyasapatil019@gmail.com','gmail'),('X','https://x.com/Jidnyasa_19','x'),('Insta','https://www.instagram.com/jidnyasapatil_19','instagram'),('CV site','https://jidnyasapatil.cv',None)])
o='https://osteoporosis-risk-detection.vercel.app/';p='https://pharmaguard-eslt.onrender.com/';s='https://ip-sepia-seven.vercel.app/'
prs=lambda r:f'{G}{r}/pulls?q=is%3Apr+is%3Amerged+author%3AJidnyasa-P'
parts=[img('hero'),social,img('h-work'),
 A(s,'sakti'),bar('i',[('Live app',s,None),('Team code',G+'IP-SAKTI/IP-SAKTI',None),('Graph build',ME+'IP-Sakti-Sahayak',None)]),
 A(o,'osteo','50%')+A(p,'pharma','50%'),
 bar6([('o',[('Live demo',o),('Code',G+'Sajiree-2005/Osteoporosis-Risk-Detection'),('Video','https://www.youtube.com/watch?v=_xJu6exkNaU')]),('p',[('Live app',p),('Code',ME+'PharmaGuard'),('Video','https://drive.google.com/file/d/1yd68zQ9uq_ff5MN0Ms0NY_7-TOGm6Okj/view')])]),
 A(ME+'PharmaSignal','pharmasignal','50%')+A(ME+'GlucoTwin','glucotwin','50%'),A(ME+'Voice-Enabled-RAG-Model','voicerag','50%')+A(ME+'AI-Powered-Cybersecurity-Threat-Detection','threat','50%'),
 A(G+'search?q=author%3AJidnyasa-P+is%3Apr+is%3Amerged+-user%3AJidnyasa-P&type=pullrequests','oss'),
 A(prs('uditt490-pixel/YuvaHub'),'yuva'),A(G+'nandinigoyaldev/Open-Source-Contribution-Atelier/pull/1658','atelier'),A(G+'TravellersMeet/travellers/pull/333','travel'),
 bar('m',[('CryptoViz PRs',prs('csxark/CryptoViz'),None),('SSRF security PRs',prs('Ganesh-403/semantic-plagiarism-detector'),None)]),
 img('wins'),img('toolkit'),img('h-graph'),img('graph'),img('snake'),img('footer'),bar('f',[('Say hello','mailto:jidnyasapatil019@gmail.com',None),('LinkedIn','https://www.linkedin.com/in/jidnyasa-patil-02a668344',None),('Portfolio','https://jidnyasapatil.cv',None)])]
if '--readme' in sys.argv: open('README.md','w').write('<p align="center">\n'+''.join(x+'\n' for x in parts)+'\n</p>\n')
else:
    pass
