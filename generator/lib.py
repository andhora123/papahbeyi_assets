import base64,cv2,html,os
import numpy as np
from playwright.sync_api import sync_playwright
im=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'avatar.png'),-1); im=cv2.resize(im,(1200,1112),interpolation=cv2.INTER_AREA)
AV='data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',im)[1]).decode()
W,H=1080,1350
DEFS='''<defs>
<filter id="b3"><feGaussianBlur stdDeviation="3"/></filter><filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b30" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-opacity=".35"/></filter>
<filter id="ts" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="7" flood-opacity=".6"/></filter>
<linearGradient id="skin" x1="0" x2="1"><stop offset="0" stop-color="#d98a68"/><stop offset=".45" stop-color="#fcb08e"/><stop offset="1" stop-color="#e2977a"/></linearGradient>
<linearGradient id="wood" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#b87a48"/><stop offset="1" stop-color="#7a4a28"/></linearGradient>
<linearGradient id="peci" x1="0" x2="1"><stop offset="0" stop-color="#15151a"/><stop offset=".4" stop-color="#3a3a44"/><stop offset="1" stop-color="#101014"/></linearGradient>
<linearGradient id="green" x1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f8a63"/><stop offset="1" stop-color="#0c5139"/></linearGradient>
<linearGradient id="fade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
</defs>'''
gid=0
def grad(a,b,c=None):
    global gid; gid+=1
    s=f'<stop offset="0" stop-color="{a}"/>'+(f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>' if c else f'<stop offset="1" stop-color="{b}"/>')
    return f'<defs><linearGradient id="g{gid}" x1="0" x2="0" y1="0" y2="1">{s}</linearGradient></defs>',f'url(#g{gid})'
def rect(x,y,w,h,f,r=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def circ(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def wall(a,b,h=H): d,f=grad(a,b); return d+rect(0,0,W,h,f)
def glow(x,y,r,c,o=.6): return circ(x,y,r,c,f'opacity="{o}" filter="url(#b30)"')
def g(s,x=0,y=0,k=1,e=''): return f'<g transform="translate({x} {y}) scale({k})" {e}>{s}</g>'
# avatar in 1932-space
def avatar(cx,top,k,eyes='',mouth='',peci=False,tint=None):
    s=f'<path d="M214 1782 H1738 L1850 2300 H100Z" fill="#544a4f"/><image href="{AV}" width="1932" height="1790"/>'
    for ex in (798,1168):
        if eyes=='closed':
            s+=f'<ellipse cx="{ex}" cy="842" rx="112" ry="66" fill="#f8a784" filter="url(#b8)"/><ellipse cx="{ex}" cy="842" rx="102" ry="54" fill="#f8a784"/><path d="M{ex-96} 850 Q{ex} 905 {ex+96} 850" stroke="#2a1a17" stroke-width="13" fill="none" stroke-linecap="round"/>'
        if eyes=='half':
            s+=f'<path d="M{ex-108} 850 Q{ex-90} 782 {ex} 782 Q{ex+90} 782 {ex+108} 850 Q{ex} 826 {ex-108} 850Z" fill="#f3a17e"/><path d="M{ex-104} 850 Q{ex} 826 {ex+104} 850" stroke="#2a1a17" stroke-width="12" fill="none" stroke-linecap="round"/>'
        if eyes=='wide':
            s+=f'<ellipse cx="{ex}" cy="838" rx="100" ry="68" fill="#fff" stroke="#2a1a17" stroke-width="8"/><circle cx="{ex}" cy="842" r="50" fill="#5a2a12"/><circle cx="{ex}" cy="842" r="27" fill="#0c0504"/><circle cx="{ex+14}" cy="826" r="9" fill="#fff"/>'
    if mouth:
        s+='<ellipse cx="997" cy="1180" rx="212" ry="66" fill="#f2a07e" filter="url(#b8)"/><ellipse cx="997" cy="1184" rx="190" ry="48" fill="#f2a07e" filter="url(#b8)"/>'
        s+={'flat':'<path d="M905 1192 Q997 1180 1090 1192" stroke="#8c3f33" stroke-width="15" fill="none" stroke-linecap="round"/>',
            'sad':'<path d="M900 1212 Q997 1158 1094 1212" stroke="#8c3f33" stroke-width="16" fill="none" stroke-linecap="round"/>',
            'open':'<ellipse cx="997" cy="1196" rx="62" ry="58" fill="#5b1c1a" stroke="#c46a58" stroke-width="13"/><ellipse cx="997" cy="1230" rx="38" ry="18" fill="#d9695f"/>'}[mouth]
    if peci:
        s+='<path d="M560 560 Q575 250 640 150 Q975 70 1310 150 Q1375 250 1392 560 Q975 400 560 560Z" fill="url(#peci)"/><path d="M640 150 Q975 70 1310 150 Q975 225 640 150Z" fill="#4a4a55"/><path d="M560 560 Q975 400 1392 560" stroke="#000" stroke-opacity=".45" stroke-width="12" fill="none"/>'
    e=f'style="filter:{tint}"' if tint else ''
    return g(s,cx-975*k,top-165*k,k,e)
def hand(x,y,item,base=760,flip=1):
    # forearm from the bottom, item is drawn at the palm, fingers in front
    s=f'<path d="M{70*flip} {base-y} Q{35*flip} {(base-y)*.5} 0 20" stroke="url(#skin)" stroke-width="78" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="15" rx="56" ry="60" fill="#f5a886"/>'
    s+=item
    for i in range(4): s+=f'<rect x="{-66*flip-25}" y="{-34+i*29}" width="54" height="25" rx="12.5" fill="#fbb08e" stroke="#cf8160" stroke-width="2.5"/>'
    return g(s,x,y)
def phone(scr,k=1): return g(rect(-68,-150,136,262,'#17181d',22,'filter="url(#sh)"')+rect(-59,-140,118,242,scr[0],15)+scr[1],k=k)
def mosque(x,y,k,c,lit='#ffd98a'):
    s=f'<path d="M-130 0 V-110 H130 V0Z M-95 -110 Q-100 -190 0 -240 Q100 -190 95 -110Z M-5 -235 h10 v-40 h-10Z M160 0 V-270 h40 V0Z M150 -270 h60 v-16 h-60Z M163 -286 Q163 -325 180 -350 Q197 -325 197 -286Z" fill="{c}"/>'
    s+=f'<path d="M8 -272 a16 16 0 1 0 0 -26 a12 12 0 1 1 0 26Z" fill="{c}"/>'
    for a in(-85,0,85): s+=f'<path d="M{a-20} 0 V-48 Q{a-20} -75 {a} -88 Q{a+20} -75 {a+20} -48 V0Z" fill="{lit}"/>'
    return g(s,x,y,k)
def window(x,y,w,h,inner,frame='#f2e3cc'):
    global gid; gid+=1
    return f'<clipPath id="c{gid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#c{gid})">{inner}</g>'+rect(x,y,w,h,'none',6,f'stroke="{frame}" stroke-width="16"')+rect(x+w/2-5,y,10,h,frame)+rect(x-22,y+h+4,w+44,18,frame,5)
def clock(x,y,r,hh,mm):
    s=circ(x,y,r,'#fff',f'stroke="#3b3f4a" stroke-width="{r*.13}" filter="url(#sh)"')
    for i in range(12): s+=f'<rect x="{x-2.5}" y="{y-r*.84}" width="5" height="{r*.15}" fill="#3b3f4a" transform="rotate({i*30} {x} {y})"/>'
    for a,l,w,c in((hh*30+mm*.5,.48,9,'#22252d'),(mm*6,.7,6,'#e0523e')): s+=f'<rect x="{x-w/2}" y="{y-r*l}" width="{w}" height="{r*l}" rx="3" fill="{c}" transform="rotate({a} {x} {y})"/>'
    return s+circ(x,y,r*.07,'#22252d')
def plant(x,y,k=1):
    s=''.join(f'<path d="M0 0 Q{-26} -80 0 -170 Q26 -80 0 0Z" fill="{c}" transform="rotate({a})"/>' for a,c in((-58,'#3c7a4c'),(55,'#3c7a4c'),(-30,'#4f9960'),(30,'#4f9960'),(0,'#63b176')))
    return g(s+'<path d="M-45 -8 H45 L34 78 H-34Z" fill="#c9693f"/><rect x="-51" y="-16" width="102" height="22" rx="5" fill="#dd7f52"/>',x,y,k)
def quran_closed(x,y,k=1,dust=False):
    s=rect(-78,-108,156,216,'url(#green)',9,'filter="url(#sh)"')+rect(-64,-94,128,188,'none',5,'stroke="#e6c25a" stroke-width="4"')
    s+=''.join(f'<rect x="-29" y="-29" width="58" height="58" fill="none" stroke="#e6c25a" stroke-width="4" transform="rotate({a})"/>' for a in(0,45))+circ(0,0,13,'#e6c25a')
    if dust: s+='<path d="M-78 -108 H78 V-78 Q50 -62 20 -80 Q-10 -60 -40 -80 Q-60 -64 -78 -78Z" fill="#cfc6b8" opacity=".85"/>'
    return g(s,x,y,k)
def quran_open(x,y,k=1):
    s='<path d="M-110 150 L70 20 M110 150 L-70 20" stroke="#8a5630" stroke-width="26" stroke-linecap="round"/>'
    s+='<path d="M-190 -45 Q-90 -85 0 -30 Q90 -85 190 -45 L175 62 Q85 25 0 75 Q-85 25 -175 62Z" fill="url(#green)" filter="url(#sh)"/><path d="M-176 -58 Q-90 -95 0 -42 V60 Q-85 12 -164 46Z" fill="#fffaf0"/><path d="M176 -58 Q90 -95 0 -42 V60 Q85 12 164 46Z" fill="#fdf3e0"/>'
    for i in range(4):
        o=i*21
        s+=f'<path d="M-150 {-44+o} Q-85 {-66+o} -22 {-32+o} M150 {-44+o} Q85 {-66+o} 22 {-32+o}" stroke="#b9a887" stroke-width="5" fill="none"/>'
    return g(s,x,y,k)
def stars(n,h,seed=3):
    import random; r=random.Random(seed)
    return ''.join(circ(r.randint(0,W),r.randint(0,h),r.choice([1.5,2,3]),'#fff',f'opacity="{r.uniform(.3,.9):.2f}"') for _ in range(n))
def text(lines,y,size=57,lh=68,fill='#fff'):
    return ''.join(f'<text x="540" y="{y+i*lh}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{size}" fill="{fill}" stroke="#101014" stroke-width="13" stroke-linejoin="round" paint-order="stroke" filter="url(#ts)">{html.escape(l)}</text>' for i,l in enumerate(lines))
P=671
def panel(inner,lines): return f'<svg width="1080" height="{P}" viewBox="0 0 1080 {P}">{inner}{rect(0,P-230,W,230,"url(#fade)")}{text(lines,P-104)}</svg>'
def duo(a,la,b,lb): return panel(a,la)+f'<svg y="{P+8}" width="1080" height="{P}">'+panel(b,lb)+'</svg>'
K=.355; T=38
def sofa(c1,c2): return rect(-40,430,1160,300,c1,50)+rect(40,480,480,220,c2,30)+rect(560,480,480,220,c2,30)
def ring(x,y,c='#fff'): return ''.join(f'<path d="M{x+s*(105+i*28)} {y-46-i*16} Q{x+s*(128+i*32)} {y} {x+s*(105+i*28)} {y+46+i*16}" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" opacity="{1-i*.3}"/>' for s in(-1,1) for i in range(2))
sky=lambda a,b,c:(lambda t:t[0]+rect(0,0,W,H,t[1]))(grad(a,b,c))
def full(inner,t): return inner+t
def render(S,out):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':W,'height':H})
        for i,s in enumerate(S,1):
            pg.set_content(f'<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{DEFS}{s}</svg>'); pg.wait_for_timeout(250)
            pg.screenshot(path=f'{out}/slide-{i}.png')
        b.close()
