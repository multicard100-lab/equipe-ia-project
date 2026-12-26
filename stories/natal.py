import random,math
from pathlib import Path
AQUI=Path(__file__).resolve().parent
random.seed(7)
pts=[(x,y) for x,y in((random.randint(0,1080),random.randint(0,1920)) for _ in range(150)) if not(170<x<910 and 1180<y<1620)]
snow=''.join(f'<circle cx="{x}" cy="{y}" r="{random.choice([2,3,3,4,6])}" fill="#fff" opacity="{random.uniform(.15,.6):.2f}"/>' for x,y in pts)
def branch(x,y,ang,L,s=1):
    o='';a=math.radians(ang)
    ex,ey=x+L*math.cos(a),y+L*math.sin(a)
    n=int(L/5)
    for i in range(n):
        t=i/n;px,py=x+(ex-x)*t,y+(ey-y)*t;l=(95*(1-t*.65))*s
        for sg in(1,-1):
            b=a+sg*math.radians(random.uniform(32,52));c=random.choice(['#2F6B4A','#3C7F58','#24563C','#4F9468'])
            o+=f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px+l*math.cos(b):.0f}" y2="{py+l*math.sin(b):.0f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    return o+f'<line x1="{x}" y1="{y}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="#5A4030" stroke-width="7" stroke-linecap="round"/>'
def ball(x,y,r,c,top=0):
    return f'<line x1="{x}" y1="{top}" x2="{x}" y2="{y-r-14}" stroke="#D9C48A" stroke-width="3"/><rect x="{x-13}" y="{y-r-18}" width="26" height="22" rx="4" fill="#D9C48A"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#br)"/>'
br=branch(-30,40,28,430)+branch(-40,-20,8,480)+branch(-30,120,58,330)+branch(1110,40,152,430)+branch(1120,-20,172,480)+branch(1110,120,122,330)
balls=ball(150,440,62,'#E0402F',150)+ball(285,330,44,'#F2C230',205)+ball(930,440,62,'#1F5FB5',150)+ball(795,330,44,'#8FA878',205)
def star(cx,cy,R,r,c):
    p=' '.join(f'{cx+(R if i%2==0 else r)*math.sin(i*math.pi/5):.1f},{cy-(R if i%2==0 else r)*math.cos(i*math.pi/5):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{c}"/>'
strap=''.join(star(540,y,17,7,'#fff') for y in range(30,470,62))
tree=''.join(f'<polygon points="{540},{t} {540-w},{b} {540+w},{b}" fill="{c}"/>' for t,b,w,c in[(870,1030,150,'#3C7F58'),(800,940,120,'#4F9468'),(735,855,88,'#6BA97F')])+'<rect x="522" y="1030" width="36" height="34" fill="#6B4A35"/>'+star(540,728,36,15,'#F2C230')+''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' for x,y,c in[(505,835,'#E0402F'),(562,815,'#F2C230'),(480,918,'#F2C230'),(540,905,'#1F5FB5'),(600,922,'#E0402F'),(455,1008,'#1F5FB5'),(520,995,'#E0402F'),(585,1004,'#F2C230'),(640,1010,'#fff')])
h=f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Inter:wght@400;600&display=swap"><style>body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 46%,#24549A 0,#143260 45%,#0C1D38 100%);text-align:center}}svg{{position:absolute;left:0;top:0}}p{{position:absolute;margin:0;left:0;width:1080px}}</style>
<svg width="1080" height="1920"><defs><radialGradient id="br" cx=".32" cy=".28" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".65"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient><linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#9AA5B1"/><stop offset=".5" stop-color="#F3F6F9"/><stop offset="1" stop-color="#8793A0"/></linearGradient><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="22" stdDeviation="24" flood-color="#000" flood-opacity=".45"/></filter></defs>
{snow}{br}{balls}<g transform="translate(0 -130)">
<g filter="url(#s)"><rect x="506" y="-10" width="68" height="500" fill="#D5382A"/><rect x="506" y="-10" width="5" height="500" fill="#A92A1F"/><rect x="569" y="-10" width="5" height="500" fill="#A92A1F"/>{strap}<rect x="498" y="478" width="84" height="34" rx="5" fill="url(#m)"/><circle cx="540" cy="536" r="24" fill="none" stroke="url(#m)" stroke-width="9"/></g>
<g filter="url(#s)"><path fill-rule="evenodd" fill="#FBF8F1" d="M280 580h520a34 34 0 0 1 34 34v664a34 34 0 0 1-34 34H280a34 34 0 0 1-34-34V614a34 34 0 0 1 34-34ZM490 612a13 13 0 0 0 0 26h100a13 13 0 0 0 0-26Z"/></g>
<rect x="520" y="546" width="40" height="86" rx="8" fill="url(#m)"/><circle cx="540" cy="572" r="6" fill="#6E7A86"/>
{tree}</g></svg>
<p style="top:972px;left:-9px;font:400 120px/1.2 'Great Vibes';color:#C9301F">Feliz Natal</p>
<p style="top:1232px;left:140px;width:800px;font:400 40px/1.4 Inter;color:#fff">Identificando pessoas, criando conexões<br>e construindo histórias.</p>
<img src="../imagens/logo.png" style="position:absolute;left:345px;top:1385px;width:390px">'''
open(AQUI/'natal.html','w').write(h)
