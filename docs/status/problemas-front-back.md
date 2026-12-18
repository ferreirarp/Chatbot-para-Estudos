# Problemas de front-end e back-end achados pelas sessões

Lugar único para registrar problemas da página (front) ou dos scripts (back) achados em qualquer
etapa, inclusive nas revisões. Não conserte aqui: registre. A Roberta decide depois quais
melhorias fazer, e a sessão front ou back executa.

Formato de cada item (uma linha ou poucas):
`- AAAA-MM-DD · sessão que achou · questão(ões) ou arquivo · o problema · como reproduzir/ver`

Quando um item for resolvido, marque `(resolvido em AAAA-MM-DD, commit xxxxxxx)` no fim da linha.

## Front (página `questoes.html`)
- 2026-12-18 · correção · redação 2008 · o tema de 2008 é resumo nosso (a prova não tem tema escrito); a tela de redação deveria indicar isso (ex.: "tema resumido a partir da proposta") · `data/redacao/propostas/2008_regular.json`

## Back (scripts e dados gerados)
- 2026-12-18 · correção · `data/redacao/propostas/` (2025, 2026) · `paginas_pdf` só traz a página dos textos; as instruções estão na página seguinte (a do rascunho). Não muda o que o aluno vê, mas quem conferir pela página indicada não acha as instruções · `comparar_redacao.py` precisou olhar a página seguinte
- 2026-12-18 · revisão · banco (extração) · defeitos de texto no banco vistos na revisão de 14/12 e enviados à correção; conferir se já resolvidos: 2021 reg D2 Q179 alternativa E corrompida ("_2_1_!_ 7!14!"); 2023 rea D2 Q179 fração quebrada ("A/A¹ 2"); 2023 rea D2 Q172 rótulos de data do gráfico soltos; 2022 reg D1 Q33 fim do enunciado repetido; 2022 rea D1 Q1-inglês texto das alternativas B, C, D deslocado · ver a questão na página ou com `scripts/ferramentas/` (conferido pela correção em 2026-12-18: 2021 Q179, 2022 Q33 e 2022 rea Q1-inglês já estavam corrigidos; 2023 rea D2 Q179 e Q172 corrigidos agora em `edicoes.json`)
- 2026-12-18 · revisão · banco (metadados) · provas sem nível de dificuldade no banco: 2019 reg D2 Q136-180; 2017 reg D1 Q46-90; 2017 rea D1 e D2 · `regra10.py checar` mostra "sem nível"
- 2026-12-18 · revisão · `scripts/fichas_enem/regra10.py` (checar) · acusa "fácil" dentro de "muito fácil" e de "para não zerar" (falso aviso de nível), ex.: 2018 rea D1 2-espanhol · `python3 scripts/fichas_enem/regra10.py checar 2018_reaplicacao_D1_CD13`
- 2026-12-18 · redação · `.gitignore` · falta a linha `data/redacao/pacotes/` (pacotes de imagens gerados por `scripts/redacao/empacotar.py`, ~20 MB, não devem ir para o git) · `grep pacotes .gitignore` não acha nada; hoje só `.git/info/exclude` local protege.
- 2026-12-18 · download · banco 1998-2008 (decisão da Roberta) · a extração e o importador só conhecem o formato de 2009 em diante (180 questões, 2 dias, 4 áreas, ITENS_PROVA com habilidade H1-H30 e TRI). De 1998 a 2008 a prova tinha 63 questões, 1 dia e outra matriz, sem TRI (a conferir nos PDFs). Precisa de: perfis de página e leitura das provas antigas; gabarito a partir do PDF, sem ITENS_PROVA; nome de arquivo e campos do banco para prova sem área/dia; redações desses anos no extrator de redação · `docs/status/download.md`, entrada de 18/12
- 2026-12-18 · download · habilidades (decisão da Roberta) · o campo de habilidade e a regra 10 das fichas supõem a matriz atual (área + H1-H30). Precisa aceitar várias matrizes: a de 1998-2008 (5 competências, 21 habilidades), a de outras fontes no futuro e as habilidades criadas pela Roberta. Sugestão: guardar em cada questão o nome da matriz junto do código · ver `data/enem/matriz_referencia.json`, `scripts/fichas_enem/regra10.py`
- 2026-12-18 · correção · extrator (recorte de figura) · linha de texto no topo da figura: 2ª linha de título centralizado ou fim de frase antes de tabela fica dentro do recorte (10 questões publicadas, corrigidas à mão: 2021 reg D1 Q014; 2021 rea D2 Q110, Q124, Q166, Q169; 2022 reg D1 Q078; 2022 rea D1 Q061, Q082; 2026 reg D2 Q173) · sinal: bloco de texto antes da figura termina em "de/da/no/em..." · lista em `docs/status/listas/revisao_publicadas_2016_2026.md`
- 2026-12-18 · correção · extrator (recorte de figura) · figura ou tabela que ocupa a largura da página é cortada pela linha entre colunas e vira 2-4 pedaços (2024 reg D2 Q169; 2025 rea D2 Q126, Q164, Q165) e figuras em grade viram pedaços fora de ordem (2023 reg D2 Q176; 2023 rea D2 Q157; 2023 reg D2 Q133, Q136) · corrigidas à mão
- 2026-12-18 · correção · `scripts/gerar_banco.py` · inclui todo arquivo de `data/enem/` (hoje entram 2009, 2010, 2011 2ª aplicação e 2014 3ª aplicação, não corrigidos: 6856 questões em vez de 5935) · a correção gera numa cópia sem esses arquivos; falta uma lista de provas liberadas (resolvido em 2026-12-18: `data/enem/provas_liberadas.txt`, lido por `gerar_banco.py`; commit nesta data)
- 2026-12-18 · correção · `data/enem/edicoes/edicoes.json` + `gerar_banco.py` · as edições são aplicadas depois do prefixo `data/enem/<ano>/` nos caminhos; figura com caminho relativo dentro de uma edição sai quebrada na página (foi o caso da 2021 reg D2 Q157, já corrigido) · sugestão: `gerar_banco.py` completar caminhos relativos das edições ou avisar
- 2026-12-18 · correção · `scripts/ferramentas/checar.py` · para com KeyError em `*_textos_base.json` (2025, 2026): o glob `*_D*_CD*.json` pega esses arquivos · `python3 scripts/ferramentas/checar.py 2025` (resolvido em 2026-12-18, commit d6c6fab)
