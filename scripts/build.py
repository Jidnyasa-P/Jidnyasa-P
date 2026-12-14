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
    p=f'assets/shots/{n}.png'
    return uri(open(p,'rb').read()) if os.path.exists(p) else uri(get(u)) if u else None
icon=lambda i:uri(get(f'https://skillicons.dev/icons?i={i}&theme=dark'))
SER="Georgia,'Times New Roman',serif"; SAN="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
def T(x,y,s,size=22,fill='#F8F0F3',f=SAN,extra=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'
def para(x,y,s,w=56,size=22,fill='#E5B5C7'): return ''.join(T(x,y+i*int(size*1.45),l,size,fill) for i,l in enumerate(textwrap.wrap(s,w)))
CSS='''.a{animation:a 11s ease-in-out infinite alternate}.b{animation:a 15s ease-in-out -6s infinite alternate-reverse}@keyframes a{from{transform:translate(-60px,-20px)}to{transform:translate(90px,35px)}}
.c{stroke-dasharray:140 860;animation:c 6s linear infinite}@keyframes c{to{stroke-dashoffset:-1000}}.f{stroke-dasharray:5 11;animation:f 1.2s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}
.u{animation:u 7s linear infinite}@keyframes u{0%{transform:translateY(20px);opacity:0}30%{opacity:1}100%{transform:translateY(-90px);opacity:0}}.p{animation:p 2.8s ease-in-out infinite}@keyframes p{50%{opacity:.35}}
.m{animation:m 30s linear infinite}@keyframes m{to{transform:translateX(-1440px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''
def svg(name,w,h,label,body,frame=True):
    stars=''.join(f'<circle class="u" style="animation-delay:-{i*.9:.1f}s" cx="{(i*137+40)%w}" cy="{h-(i*53)%max(h-40,1)}" r="1.8" fill="#E5B5C7"/>' for i in range(8))
    edge=f'<rect x="10" y="8" width="{w-20}" height="{h-16}" rx="20" fill="#190B12" fill-opacity=".72" stroke="#701A3D"/><rect class="c" pathLength="1000" x="10" y="8" width="{w-20}" height="{h-16}" rx="20" fill="none" stroke="#E5B5C7" stroke-width="2.5"/>' if frame else ''
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}"><style>{CSS}</style><defs><radialGradient id="g"><stop stop-color="#701A3D" stop-opacity=".75"/><stop offset="1" stop-color="#701A3D" stop-opacity="0"/></radialGradient></defs><rect width="{w}" height="{h}" fill="#10070C"/><ellipse class="a" cx="{w*.2}" cy="{h*.25}" rx="{w*.4}" ry="{min(h*.6,260)}" fill="url(#g)"/><ellipse class="b" cx="{w*.8}" cy="{h*.8}" rx="{w*.35}" ry="{min(h*.5,220)}" fill="url(#g)"/>{stars}{edge}{body}</svg>'
    X.parseString(s); open(f'assets/{name}.svg','w').write(s)

# hero
av=uri(get('https://avatars.githubusercontent.com/u/183466159?v=4'))
face=f'<clipPath id="v"><circle cx="360" cy="170" r="104"/></clipPath><image href="{av}" x="256" y="66" width="208" height="208" clip-path="url(#v)"/>' if av else T(360,196,'JP',76,f=SER,extra='text-anchor="middle"')
orbit=''.join(f'<g><ellipse cx="360" cy="170" rx="{rx}" ry="{ry}" fill="none" stroke="#C77B9B" stroke-opacity=".45"/><circle r="5" fill="#F8F0F3"><animateMotion dur="{d}s" repeatCount="indefinite" path="M{360-rx} 170a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0"/></circle></g>' for rx,ry,d in((215,70,8),(150,135,13)))
sheen='<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" x2="360" spreadMethod="reflect"><stop stop-color="#F8F0F3"/><stop offset=".5" stop-color="#C77B9B"/><stop offset="1" stop-color="#F8F0F3"/><animateTransform attributeName="gradientTransform" type="translate" from="0" to="720" dur="6s" repeatCount="indefinite"/></linearGradient>'
svg('hero',720,590,'Jidnyasa Patil, AI/ML and full-stack developer. I build AI that shows its work.',sheen+orbit+'<circle cx="360" cy="170" r="108" fill="#451126" stroke="#E5B5C7" stroke-width="2"/>'+face
 +T(360,400,'Jidnyasa Patil',82,'url(#s)',SER,'text-anchor="middle"')+T(360,452,'I build AI that shows its work.',32,'#E5B5C7',SER,'text-anchor="middle" font-style="italic"')
 +T(360,498,'AI/ML developer, full-stack engineer, creative technologist',22,extra='text-anchor="middle"')
 +para(78,536,'Deep learning, retrieval and LLM features, shipped as products people can question.',62,20),False)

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
def card(n,title,tag,desc,tech,steps,img):
    top=f'<clipPath id="k"><rect x="28" y="26" width="664" height="320" rx="14"/></clipPath><rect x="28" y="26" width="664" height="320" rx="14" fill="#10070C"/>'
    top+=f'<image href="{img}" x="28" y="26" width="664" height="320" preserveAspectRatio="xMidYMid meet" clip-path="url(#k)"/>' if img else '<g transform="translate(0 46)">'+flow(steps)+'</g>'
    svg(n,720,640,f'{title}. {tag} {desc} Built with {tech}.',top+T(36,402,title,44,f=SER)+T(36,440,tag,23,'#C77B9B',SER,'font-style="italic"')+para(36,482,desc,60,21)+para(36,590,tech,62,20,'#F8F0F3'))
card('osteo','OsteoAI','Screening signals from a routine hand X-ray.','Joins X-ray features with patient metadata and uses Grad-CAM to show where the model looked. Assistive research, not diagnosis.','Python, TensorFlow, EfficientNetV2S, OpenCV, React',['Hand|X-ray','Image +|metadata','Risk|estimate','Grad-CAM|view'],shot('osteo','https://d112y698adiu2z.cloudfront.net/photos/production/software_thumbnail_photos/004/666/167/datas/medium.jpg'))
card('pharma','PharmaGuard','From genetic variants to readable medication risk.','Parses VCF files, maps genes to phenotypes, classifies drug risk and writes clinical explanations with an LLM.','React, Node.js, Groq, LLMs, VCF',['VCF|file','Gene and|phenotype','Drug|risk','LLM|explanation'],shot('pharma','https://github.com/user-attachments/assets/18f956b1-4f58-4420-a2fb-1a8ee507c9bd'))
card('sakti','IP-SAKTI Sahayak','Answers with sources, or no answer.','Multilingual IP and regulatory guidance: hybrid retrieval, knowledge graph, citation checks, confidence scoring and expert escalation.','Python, FastAPI, React, Qdrant, Neo4j, MongoDB, Gemini',['Question','BM25 +|vectors','Citation|check','Answer or|escalate'],shot('ip-sakti',None))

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
svg('oss',720,330,f'Open source: {count} merged pull requests in other people\'s repositories. SSoC 25 and ECSoC 26.',
 T(360,74,'Open source',46,f=SER,extra='text-anchor="middle"')+T(360,212,count,140,'#F8F0F3',SER,'text-anchor="middle"')+T(360,256,'merged pull requests in other people’s repositories',23,'#E5B5C7',extra='text-anchor="middle"')+T(360,298,'SSoC ’25 and ECSoC ’26 participant',20,'#C77B9B',extra='text-anchor="middle"'))
def pr(n,big,unit,name,desc): svg(n,720,230,f'{name}: {big} {unit}. {desc}',T(36,108,big,70 if len(big)<4 else 48,'#E5B5C7',SER)+T(38,142,unit,18,'#C77B9B')+'<path d="M196 40V190" stroke="#701A3D"/>'+T(220,66,name,28,f=SER)+para(220,104,desc,44,20)+T(220,200,'Open the pull requests',17,'#C77B9B',extra='text-decoration="underline"'))
pr('yuva','15','merged PRs','YuvaHub','Made scheduled jobs safer: atomic reminders, idempotent digests, no overlapping runs, bounded delivery.')
pr('atelier','#1658','merged','Contribution Atelier','Enforced unique usernames in GitHub authentication, closing an identity collision.')
pr('travel','#333','merged','TravellersMeet','Built a secure account-deletion workflow that gives users control of their data.')

xs=[120,360,600]
svg('wins',720,230,'9 hackathon wins: 3 national-level, 1 international',T(360,52,'Under a deadline',32,f=SER,extra='text-anchor="middle"')+'<rect class="p" x="490" y="68" width="200" height="134" rx="14" fill="#451126" stroke="#E5B5C7"/>'+''.join(T(x,140,n,72,f=SER,extra='text-anchor="middle"')+T(x,182,t,18,'#E5B5C7',extra='text-anchor="middle"') for x,n,t in zip(xs,'931',['hackathon wins','national-level','international'])))

rows=[('Languages','Python, TypeScript, JavaScript, C, C++, Java, SQL','py,ts,js,c,cpp,java'),('Product','HTML, CSS, React, Node.js, FastAPI','html,css,react,nodejs,fastapi'),('AI and data','TensorFlow, scikit-learn, OpenCV, NumPy, Pandas, Jupyter','tensorflow,sklearn,opencv'),('Cloud and tools','AWS, Firebase, MongoDB, Supabase, Git, GitHub','aws,firebase,mongodb,supabase,git,github')]
body=T(34,64,'Toolkit',40,f=SER)
for i,(k,v,ids) in enumerate(rows):
    y=96+i*130; im=icon(ids); n=len(ids.split(','))
    body+=T(36,y+10,k,21,'#C77B9B')+(f'<image href="{im}" x="36" y="{y+22}" width="{n*56}" height="48"/>' if im else '')+para(36,y+(100 if im else 46),v,62,19)
body+=f'<g class="m">{T(34,646,words,24,"#C77B9B",SER,"textLength=\'1400\'")}{T(1474,646,words,24,"#C77B9B",SER,"textLength=\'1400\'")}</g>'
svg('toolkit',720,670,'Toolkit: '+'; '.join(k+': '+v for k,v,_ in rows)+'. Retrieval and LLMs: Qdrant, Neo4j, Gemini, Groq, Tavily.',body)
head('h-graph','Commit trail','My real contribution graph, eaten daily')
svg('footer',720,150,'Make it work. Then make it explain itself.',T(360,66,'Make it work. Then make it explain itself.',27,f=SER,extra='text-anchor="middle" font-style="italic"')+'<path class="c" pathLength="1000" d="M30 110C180 60 300 150 440 105S620 80 690 100" fill="none" stroke="#E5B5C7" stroke-width="3"/>',False)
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
social=bar('s',[('GitHub',ME[:-1],'github'),('LinkedIn','https://www.linkedin.com/in/jidnyasa-patil-02a668344','linkedin'),('Email','mailto:jidnyasapatil019@gmail.com','gmail'),('X','https://x.com/Jidnyasa_19','twitter'),('Insta','https://www.instagram.com/jidnyasapatil_19','instagram'),('CV site','https://jidnyasapatil.cv',None)])
o='https://osteoporosis-risk-detection.vercel.app/';p='https://pharmaguard-eslt.onrender.com/';s='https://ip-sepia-seven.vercel.app/'
prs=lambda r:f'{G}{r}/pulls?q=is%3Apr+is%3Amerged+author%3AJidnyasa-P'
parts=[img('hero'),social,img('h-work'),
 A(o,'osteo'),bar('o',[('Live demo',o,None),('Code',G+'Sajiree-2005/Osteoporosis-Risk-Detection',None),('Devpost','https://devpost.com/software/osteoai-ai-based-osteoporosis-risk-detection-gim7a9',None),('Video','https://www.youtube.com/watch?v=_xJu6exkNaU',None)]),
 A(p,'pharma'),bar('p',[('Live app',p,None),('Code',ME+'PharmaGuard',None),('Video','https://drive.google.com/file/d/1yd68zQ9uq_ff5MN0Ms0NY_7-TOGm6Okj/view',None)]),
 A(s,'sakti'),bar('i',[('Live app',s,None),('Team code',G+'IP-SAKTI/IP-SAKTI',None),('Graph build',ME+'IP-Sakti-Sahayak',None)]),
 A(ME+'PharmaSignal','pharmasignal','50%')+A(ME+'GlucoTwin','glucotwin','50%'),A(ME+'Voice-Enabled-RAG-Model','voicerag','50%')+A(ME+'AI-Powered-Cybersecurity-Threat-Detection','threat','50%'),
 A(G+'search?q=author%3AJidnyasa-P+is%3Apr+is%3Amerged+-user%3AJidnyasa-P&type=pullrequests','oss'),
 A(prs('uditt490-pixel/YuvaHub'),'yuva'),A(G+'nandinigoyaldev/Open-Source-Contribution-Atelier/pull/1658','atelier'),A(G+'TravellersMeet/travellers/pull/333','travel'),
 bar('m',[('CryptoViz PRs',prs('csxark/CryptoViz'),None),('SSRF security PRs',prs('Ganesh-403/semantic-plagiarism-detector'),None)]),
 img('wins'),img('toolkit'),img('h-graph'),img('snake'),img('footer')]
if '--readme' in sys.argv: open('README.md','w').write('<p align="center">\n'+''.join(x+'\n' for x in parts)+'\n</p>\n')
else:
    pass
