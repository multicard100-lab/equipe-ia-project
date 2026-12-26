import random,math
from pathlib import Path
AQUI=Path(__file__).resolve().parent
random.seed(11)
free=lambda x,y:not(130<x<950 and 1190<y<1620)
snow=''.join(f'<circle cx="{x}" cy="{y}" r="{random.choice([2,2,3,4])}" fill="{random.choice(["#fff","#F2C230"])}" opacity="{random.uniform(.2,.7):.2f}"/>' for x,y in((random.randint(0,1080),random.randint(0,1920)) for _ in range(160)) if free(x,y))
def star(cx,cy,R,r,c):
    p=' '.join(f'{cx+(R if i%2==0 else r)*math.sin(i*math.pi/5):.1f},{cy-(R if i%2==0 else r)*math.cos(i*math.pi/5):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{c}"/>'
def fw(cx,cy,R,c,c2):
    o=f'<circle cx="{cx}" cy="{cy}" r="{R*1.15}" fill="{c}" opacity=".13" filter="url(#bl)"/>'
    for k,(n,f,col) in enumerate([(26,1,c),(18,.68,c2),(12,.38,'#fff')]):
        for i in range(n):
            a=2*math.pi*(i+k*.5)/n;L=R*f*random.uniform(.9,1.08)
            x1,y1=cx+L*.35*math.cos(a),cy+L*.35*math.sin(a);x2,y2=cx+L*math.cos(a),cy+L*math.sin(a)+R*.05*f
            o+=f'<path d="M{x1:.0f} {y1:.0f}Q{(x1+x2)/2:.0f} {(y1+y2)/2-R*.03:.0f} {x2:.0f} {y2:.0f}" stroke="{col}" stroke-width="{max(2,R/55):.1f}" stroke-linecap="round" fill="none" opacity=".85"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="{max(3,R/32):.1f}" fill="{col}"/>'
    return o
fires=fw(205,235,200,'#FF5A48','#FFC9A0')+fw(900,140,145,'#F2C230','#FFF0B8')+fw(95,760,135,'#5FA8FF','#CFE4FF')+fw(985,850,125,'#A9D08C','#E6F5D8')+fw(130,1735,95,'#F2C230','#FFF0B8')+fw(950,1735,95,'#FF5A48','#FFC9A0')
strap=''.join(star(540,y,17,7,'#10233F') for y in range(22,340,62))
mx,my=580,590
sp=''
for i in range(210):
    d=random.uniform(8,1)**1.0*random.uniform(8,42);a=math.radians(40+random.gauss(0,5+d/28));x,y=mx+d*math.sin(a),my-d*math.cos(a)
    r=random.uniform(4,13)*(1.15-d/520);sp+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{max(3,r):.1f}" fill="{random.choice(["#F2C230","#F7DE8B","#E9B53A","#FFF6D6"])}" stroke="#D9A62E" stroke-width="1"/>'
bottle='''<g transform="translate(478 712) rotate(40)"><path d="M-54 190V40C-54 -5 -20 -20 -20 -62V-150H20V-62C20 -20 54 -5 54 40V190Q54 212 32 212H-32Q-54 212 -54 190Z" fill="#1F5A3C"/><path d="M-40 185V45C-40 10 -12 -10 -10 -50" stroke="#6BA97F" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/><path d="M-20 -150H20V-60Q22 -42 27 -30H-27Q-22 -42 -20 -60Z" fill="#E9B53A"/><rect x="-25" y="-156" width="50" height="18" rx="6" fill="#C98F1E"/><rect x="-54" y="62" width="108" height="94" fill="#FBF3DC"/><rect x="-54" y="70" width="108" height="5" fill="#C9301F"/><rect x="-54" y="143" width="108" height="5" fill="#C9301F"/>'''+star(0,110,27,11,'#E9B53A')+'</g>'
cork='<g transform="translate(815 352) rotate(50) scale(1.25)"><path d="M-17 -8H17L20 40H-20Z" fill="#C79A63"/><path d="M-26 -8Q-26 -38 0 -38Q26 -38 26 -8Z" fill="#DDB37D"/><path d="M-10 6V34M4 2V30" stroke="#A67A45" stroke-width="3" stroke-linecap="round"/></g>'
h=f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Inter:wght@400;600&family=Space+Grotesk:wght@700&display=swap"><style>body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 46%,#24549A 0,#143260 45%,#0C1D38 100%);text-align:center}}svg{{position:absolute;left:0;top:0}}p{{position:absolute;margin:0;left:0;width:1080px}}</style>
<svg width="1080" height="1920"><defs><linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#9AA5B1"/><stop offset=".5" stop-color="#F3F6F9"/><stop offset="1" stop-color="#8793A0"/></linearGradient><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="22" stdDeviation="24" flood-color="#000" flood-opacity=".45"/></filter></defs>
{snow}{fires}
<rect x="506" y="-10" width="68" height="370" fill="#F2C230"/><rect x="506" y="-10" width="5" height="370" fill="#C99A1C"/><rect x="569" y="-10" width="5" height="370" fill="#C99A1C"/>{strap}<rect x="498" y="348" width="84" height="34" rx="5" fill="url(#m)"/><circle cx="540" cy="406" r="24" fill="none" stroke="url(#m)" stroke-width="9"/>
<g filter="url(#s)" transform="translate(0 -130)"><path fill-rule="evenodd" fill="#FBF8F1" d="M280 580h520a34 34 0 0 1 34 34v664a34 34 0 0 1-34 34H280a34 34 0 0 1-34-34V614a34 34 0 0 1 34-34ZM490 612a13 13 0 0 0 0 26h100a13 13 0 0 0 0-26Z"/></g>
<rect x="520" y="416" width="40" height="86" rx="8" fill="url(#m)"/><circle cx="540" cy="442" r="6" fill="#6E7A86"/>
{bottle}{sp}{cork}</svg>
<p style="top:930px;left:-6px;font:400 86px/1.2 'Great Vibes';color:#C9301F">Feliz Ano Novo</p>
<p style="top:1044px;font:700 104px/1 'Space Grotesk';color:#17509E">2027</p>
<p style="top:1232px;left:140px;width:800px;font:400 40px/1.4 Inter;color:#fff">Identificando pessoas, criando conexões<br>e construindo histórias.</p>
<img src="../imagens/logo.png" style="position:absolute;left:345px;top:1385px;width:390px">'''
open(AQUI/'ano_novo.html','w').write(h)
