import json,re
from pathlib import Path
AQUI=Path(__file__).resolve().parent;P=str(AQUI)+'/'
j=json.load(open(P+'deck.json'));css=open(P+'deck.css').read()
m={'540567b4d3095f146d773c54e2329146':'credenciais-b.jpg','034497172e24e77690b357dfbb6c7842':'crachas.jpg','09180f397f148f8fc26caee4e89bb4d6':'cordoes.jpg','4e3027018ac53e3f85a16a2c0b135c16':'cordoes2.jpg','aa6979aadcf0bf5ed27b1bcf2dfc9ae7':'logo.png'}
h=''.join(open(P+f'slides/{i}.html').read() for i in j['order'])
h=re.sub(r'<aside>.*?</aside>','',h)
for k,v in m.items():h=h.replace('/_blob/'+k,'../imagens/'+v)
assert '\u2014' not in h
links=''.join(f'<link rel="stylesheet" href="{f["href"]}">' for f in j['faces'].values())
open(AQUI/'apresentacao.html','w').write(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{j["title"]}</title>{links}<style>@page{{size:1920px 1080px;margin:0}}body{{margin:0}}{css}section{{position:relative;width:1920px;height:1080px;overflow:hidden;break-after:page;-webkit-print-color-adjust:exact}}section:last-child{{break-after:auto}}</style>{h}')
