// Gera as imagens dos stories e o PDF da apresentação a partir dos arquivos .html
const { chromium } = require('playwright');
const { pathToFileURL } = require('url');
const path = require('path');
const pecas = [
  ['stories/natal.html', 'stories/Story Natal Multicard.png', 1080, 1920],
  ['stories/ano_novo.html', 'stories/Story Ano Novo Multicard.png', 1080, 1920],
  ['stories/igreja_foto.html', 'stories/Story Igreja Foto Multicard.png', 1080, 1920],
  ['apresentacao/apresentacao.html', 'apresentacao/Apresentacao Multicard.pdf', 1920, 1080],
];
(async () => {
  const proxy = process.env.HTTPS_PROXY;
  const b = await chromium.launch(proxy ? { proxy: { server: proxy } } : {});
  for (const [html, saida, width, height] of pecas) {
    const p = await b.newPage({ viewport: { width, height } });
    await p.goto(pathToFileURL(path.join(__dirname, html)).href, { timeout: 30000 });
    await p.evaluate(() => document.fonts.ready);
    const destino = path.join(__dirname, saida);
    if (saida.endsWith('.pdf')) await p.pdf({ path: destino, width: '1920px', height: '1080px', printBackground: true });
    else await p.screenshot({ path: destino });
    await p.close();
  }
  await b.close();
})();
