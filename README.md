# equipe-ia-project

Materiais de divulgação da Multicard Identificações.

- `apresentacao/`: apresentação comercial em PDF e os arquivos de cada slide
- `stories/`: stories de Natal e de Ano Novo
- `imagens/`: logotipo e fotos usados nas peças

## Gerar as peças de novo

Precisa de Python 3 e de Node com o Playwright instalado.

```bash
python3 stories/natal.py && python3 stories/ano_novo.py && python3 apresentacao/gerar.py && node gerar.js
```
