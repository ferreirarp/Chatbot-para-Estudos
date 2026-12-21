# Regras: correção (áreas correção e revisão)

- Correção só em `data/enem/edicoes/edicoes.json`, nunca no JSON de origem; caminho de figura completo na edição;
  `*_ed1.png` vai para o git.
- Liberar prova: linha em `data/enem/provas_liberadas.txt` + `gerar_banco.py`; conferir que fora dela só muda
  `dificuldade`.
- Decisões da Roberta (20/12): crédito na figura → texto; fórmula impossível em texto → figura; índice com "_".
- 1998-2008 sem `blocos`: a página mostra a imagem inteira da questão; conferir o recorte à vista.
- PDFs de 1998-2008: `https://download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf`, com
  `baixar()` e `contexto_ssl()` de `scripts/comum.py`.
- De 2009 em diante, o 1º dia é Humanas + Natureza e o 2º é Linguagens + Matemática (não confundir ao planejar amostras).
