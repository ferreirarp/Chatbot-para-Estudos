# Revisão das questões publicadas (2016-2026), sessão de correção

Ordem da dona (18/12/2026): rever as publicadas antes de corrigir 2009/2010.
Nada vai para a página sem a revisão completa e o sim da dona.

## Método
1. `scripts/ferramentas/checar.py <ano>` em 2016-2026 → `checar_2016_2026.txt` (262 linhas; em 2025/2026 rodado
   numa cópia que pula `*_textos_base.json`, porque o script original para com KeyError nesses arquivos).
2. `comparar_pdf.py` (nesta pasta): texto do banco final × texto do PDF de cada questão → `comparar_pdf_2016_2026.tsv`.
   PDFs em `.cache/enem/<ano>/` (baixados com `baixar()`). Colunas: sobra ausente do PDF; sobra fora do trecho
   (palavra que existe em outra parte do PDF); falta (6+ palavras seguidas do PDF que não estão no banco).
   Resultado (600 linhas): 22 com sobra ausente; 71 com sobra fora do trecho; 103 só-texto com falta;
   403 com figura e falta (quase sempre texto de dentro da figura); 13 sem cabeçalho achado (2026).
3. Conferir as suspeitas ao lado da prova; corrigir em `edicoes.json` com `editar.py`.

## Andamento
- [x] Sobra ausente do PDF (22): 20 são notação partida no PDF (fórmulas, índices, ângulos, ligadura "ff"); 2 defeitos reais corrigidos:
  - 2020 regular D1 Q006 e 2020 reaplicação D1 Q006: enunciado começava com "QQuueessttõãoes 6 d e 0 6 a 45" (título em negrito falso). Corrigido.
  - A conferir na prova: 2026 regular D2 Q117 ("Microbiologia ... Rio de Janeiro: Artmed" não está no texto do PDF); 2022 reaplicação D2 Q155 ("N0").
- [x] Busca de letras dobradas no banco inteiro: lixo de figura só no campo `enunciado` (não aparece na página quando há blocos; não corrigido): 2016 reap D1 Q031; 2021 reap D1 Q003-espanhol, Q058; 2022 reg D1 Q009, Q082; 2023 reap D2 Q097.
- [ ] Sobra fora do trecho (71)
- [ ] Falta em questões só de texto (103)
- [ ] Sem cabeçalho (13, 2026)
- [ ] Figura com falta (403) e avisos do checar.py (262): por amostra/triagem
