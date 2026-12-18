# Problemas de front-end e back-end achados pelas sessões

Lugar único para registrar problemas da página (front) ou dos scripts (back) achados em qualquer
etapa, inclusive nas revisões. Não conserte aqui: registre. A Roberta decide depois quais
melhorias fazer, e a sessão front ou back executa.

Formato de cada item (uma linha ou poucas):
`- AAAA-MM-DD · sessão que achou · questão(ões) ou arquivo · o problema · como reproduzir/ver`

Quando um item for resolvido, marque `(resolvido em AAAA-MM-DD, commit xxxxxxx)` no fim da linha.

## Front (página `questoes.html`)

## Back (scripts e dados gerados)
- 2026-12-18 · revisão · banco (extração) · defeitos de texto no banco vistos na revisão de 14/12 e enviados à correção; conferir se já resolvidos: 2021 reg D2 Q179 alternativa E corrompida ("_2_1_!_ 7!14!"); 2023 rea D2 Q179 fração quebrada ("A/A¹ 2"); 2023 rea D2 Q172 rótulos de data do gráfico soltos; 2022 reg D1 Q33 fim do enunciado repetido; 2022 rea D1 Q1-inglês texto das alternativas B, C, D deslocado · ver a questão na página ou com `scripts/ferramentas/`
- 2026-12-18 · revisão · banco (metadados) · provas sem nível de dificuldade no banco: 2019 reg D2 Q136-180; 2017 reg D1 Q46-90; 2017 rea D1 e D2 · `regra10.py checar` mostra "sem nível"
- 2026-12-18 · revisão · `scripts/fichas_enem/regra10.py` (checar) · acusa "fácil" dentro de "muito fácil" e de "para não zerar" (falso aviso de nível), ex.: 2018 rea D1 2-espanhol · `python3 scripts/fichas_enem/regra10.py checar 2018_reaplicacao_D1_CD13`
- 2026-12-18 · redação · `.gitignore` · falta a linha `data/redacao/pacotes/` (pacotes de imagens gerados por `scripts/redacao/empacotar.py`, ~20 MB, não devem ir para o git) · `grep pacotes .gitignore` não acha nada; hoje só `.git/info/exclude` local protege.
