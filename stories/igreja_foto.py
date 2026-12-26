from pathlib import Path
AQUI = Path(__file__).resolve().parent
AZUL, OURO = '#0F2442', '#A8762A'
ic = {
 'escudo': '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
 'equipe': '<circle cx="12" cy="8" r="3"/><path d="M6.5 19c0-7 11-7 11 0z"/><circle cx="5" cy="10" r="2"/><circle cx="19" cy="10" r="2"/><path d="M2 17c0-3 1.500-4 3.500-4M22 17c0-3-1.500-4-3.500-4"/>',
 'cracha': '<rect x="6" y="7" width="12" height="14" rx="2"/><path d="M9 7l3-5 3 5"/><circle cx="12" cy="12" r="2"/><path d="M9 18h6"/>',
 'coracao': '<path d="M12 20C4 14 3 10 4.500 7.500 6.500 4.500 10.500 5 12 8c1.500-3 5.500-3.500 7.500-.5C21 10 20 14 12 20z"/>',
}
itens = [('escudo', 'Mais organização', 'e segurança no ministério'), ('equipe', 'Equipe identificada', 'em cada departamento'),
         ('cracha', 'Crachá e cordão', 'feitos na Multicard'), ('coracao', 'Personalizado', 'com o nome da sua igreja')]
lista = ''.join(f'''<div class="item" style="top:{690+i*158}px"><svg width="76" height="76" viewBox="-6 -6 36 36"><circle cx="12" cy="12" r="18" fill="{AZUL}"/><g fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round">{ic[a]}</g></svg><div><b>{b}</b><br>{c}</div></div>''' for i, (a, b, c) in enumerate(itens))
arco = 'M456 1500V690A312 330 0 0 1 1080 690V1500Z'
zap = '<path d="M16 3a13 13 0 0 0-11.200 19.600L3 29l6.600-1.700A13 13 0 1 0 16 3z" fill="none" stroke="#E0AE4A" stroke-width="2.400"/><path d="M11.500 9.500c-2 1.500-1.500 5 2.500 9s7.500 4.500 9 2.500l-.3-1.500-3-1.500-1.500 1.500c-2-.8-3.700-2.500-4.500-4.500l1.500-1.500-1.500-3.500z" fill="#E0AE4A"/>'

html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800&family=Mr+Dafoe&display=swap">
<style>body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:linear-gradient(120deg,#FFFFFF,#F7F2E8);font-family:Montserrat;color:{AZUL}}}body>svg{{position:absolute;left:0;top:0}}p{{position:absolute;margin:0}}
.item{{position:absolute;left:44px;width:400px;display:flex;gap:18px;align-items:center;font-size:27px;font-weight:500;line-height:1.25}}.item svg{{flex:none}}.item b{{color:{OURO};font-weight:800}}</style>
<svg width="1080" height="1920"><defs><clipPath id="a"><path d="{arco}"/></clipPath><linearGradient id="o" x1="0" x2="1"><stop offset="0" stop-color="#C08A35"/><stop offset=".5" stop-color="#EFC873"/><stop offset="1" stop-color="#B07A28"/></linearGradient></defs>
<image href="../imagens/igreja-voluntario.jpg" x="389" y="360" width="788" height="1029" preserveAspectRatio="none" clip-path="url(#a)"/>
<path d="M456 1500V690A312 330 0 0 1 1080 690" fill="none" stroke="url(#o)" stroke-width="9"/>
<path d="M0 1372Q480 1420 1080 1350V1920H0Z" fill="{AZUL}"/><path d="M0 1372Q480 1420 1080 1350" fill="none" stroke="url(#o)" stroke-width="12"/>
<path d="M448 1432V1552" stroke="#5B6E8C" stroke-width="2"/><g transform="translate(486 1444) scale(2.900)">{zap}</g></svg>
<p style="left:60px;top:206px;font-size:62px;font-weight:800;letter-spacing:-.5px">CREDENCIAL PARA</p>
<p style="left:56px;top:222px;font:400 190px/1.150 'Mr Dafoe';color:{OURO}">igreja</p>
<p style="left:48px;top:500px;width:392px;font-size:30px;font-weight:500;line-height:1.350">Mais do que um crachá, um símbolo de <b>propósito, serviço e pertencimento.</b></p>
{lista}
<img src="../imagens/logo.png" style="position:absolute;left:112px;top:1424px;width:260px">
<p style="left:600px;top:1440px;color:#fff;font-size:30px;font-weight:700">FALE CONOSCO!</p>
<p style="left:600px;top:1480px;color:#fff;font-size:48px;font-weight:800;white-space:nowrap">(12) 98817-4341</p>
<p style="left:0;width:1080px;text-align:center;top:1586px;color:#EFD9A8;font-size:28px;font-weight:500">Identificando pessoas, criando conexões e construindo histórias.</p>'''
open(AQUI/'igreja_foto.html', 'w').write(html)
