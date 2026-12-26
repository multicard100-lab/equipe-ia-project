# equipe-ia-project

Materiais de divulgação da Multicard Identificações.

- `apresentacao/`: apresentação comercial em PDF e os arquivos de cada slide
- `stories/`: stories de Natal, de Ano Novo e de credenciais para igreja
- `imagens/`: logotipo e fotos usados nas peças

## Gerar as peças de novo

Precisa de Python 3 e de Node com o Playwright instalado.

```bash
python3 stories/natal.py && python3 stories/ano_novo.py && python3 stories/igreja_foto.py && python3 apresentacao/gerar.py && node gerar.js
```
