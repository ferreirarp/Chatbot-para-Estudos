# Situação: sessão revisao (ENEM 4)

Versão compactada em 21/12/2026. O histórico detalhado de 13 a 19/12 (relatos por questão, versões da
página) está no git: `git show 3e3fe00:docs/status/revisao.md`.

## RESUMO PARA RETOMAR (21/12/2026)

- **Feito (21/12):** revisão dos comentários de redação de **1998, 1999 e 2000**; 3 ajustes pedidos à sessão de fichas (seção própria abaixo). Ajustes aplicados pela
  sessão de fichas (commit b8661e16) e conferidos em 22/12: auditor "ok" nos três e os três trechos lidos, corretos.
- **Comentários de redação:** 46 revisados (1998 a 2026). 5 corrigidos direto no JSON em 18/12 (2015-2026,
  que não são gerados por script). Os 9 ajustes pedidos à sessão de fichas para 2003-2014 (palavras-chave
  interpretativas e a frase "regras desse jogo" de 2003) **já foram aplicados** por ela (conferido em 21/12;
  `auditar_redacao.py` agora dá 6 apontamentos, todos mantidos de propósito: 2003 "regras do jogo",
  2005 e 2014 "criança", 2008 três termos da proposta, porque o tema de 2008 é resumo nosso).
- **Links dos repertórios: nenhum testado.** A rede das sessões na nuvem bloqueia planalto, ibge, senado,
  agenciagov etc. Erro de conexão ali não é link quebrado. Fatos sem fonte acessível, não conferidos:
  Ancine "8% dos municípios com cinema" (2019 reg); IBGE sub-registro 2,59%/2,06% (2021 reg); resgatados em
  café (214) e cebola (194) em 2024 (2025 Belém).
- **Fichas de questões:**
  - Publicadas (2016-2026 e banco de 200; 4 270 fichas): revisão da habilidade concluída em 18/12
    (etapa 1, script em todas: 5 corrigidas; etapa 2, amostra lida de 126: 0). As 4 provas corrigidas
    (2020 rea D1, 2021 rea D1, 2021 rea D2, 2025 reg D2; `.json` e `.js`) **não foram publicadas**.
  - **2015 inteiro revisado** (4 provas, 370 fichas; 18 e 19/12): auditor + amostra lida de 41, nada
    corrigido. Não publicado.
  - **2014 revisado** (6 provas, 22/12; 4 ajustes pedidos; falta só a Q148 da 3ª D2, que espera correção e ficha;
    seção própria abaixo).
  - **2013 revisado** (4 provas, 22/12; nenhum ajuste; seção própria abaixo). Ainda não revisadas: 2009-2012 e 1998-2008.
- **Publicar:** só depois da revisão completa e com o sim da Roberta (CLAUDE.md). Nada desta sessão foi
  publicado desde 14/12 (página versão 76). O que espera o sim: as 4 provas acima, 2015 inteiro e os 43
  comentários de redação (a página ainda não tem tela de redação).
- **Decisão da Roberta (21/12/2026): não publicar os 46 comentários de redação** (1998-2026) até as três condições:
  (1) a sessão de fichas aplicar os 3 ajustes de 1998 e 2000 (pedidos em `docs/status/fichas.md`);
  (2) esta sessão conferir com `auditar_redacao.py` e ler os três trechos; (3) a página ter a tela de redação.
  Situação em 22/12: (1) e (2) cumpridas; falta (3), que é da área front.
  Mesmo com as três cumpridas, publicar só com o sim dela.
- **Pendente de decisão de outras áreas** (não fazer aqui): nível de dificuldade só no final (decisão em
  `docs/plano.md`); problemas de banco e de scripts estão em `docs/status/problemas-front-back.md`.

## Regras e alertas desta área

- **Lotes antigos** `scripts/fichas_enem/r20*_lote*.py` (2019-2026) não reproduzem o JSON atual; rodar um
  desfaz correções em ~500 fichas. Não rodar lote antigo inteiro.
- **Correção de ficha publicada** sempre por complemento: `scripts/fichas_enem/regra10/<prova>.json`
  ("trocar") + `python3 scripts/fichas_enem/regra10.py aplicar` + `python3 scripts/comentarios.py` (0 erro).
  O `salvar()` dos lotes também aplica o complemento, então a correção sobrevive.
- **Comentário de redação gerado por script de outra área** (1998-2014, scripts `redacao_*.py` da sessão
  de fichas): não editar o JSON (a próxima execução desfaz). Pedir o ajuste no `docs/status/fichas.md`.
  Os de 2015-2026 não têm script: corrigir direto no JSON e rodar `python3 scripts/redacao/empacotar.py`.
- **`auditar_habilidade.py` grava por cima** de `docs/status/revisao_auditoria/habilidade.md/.json`
  (relatório das publicadas). Depois de rodar numa prova nova, restaurar com
  `git checkout -- docs/status/revisao_auditoria/`.
- **`data/redacao/pacotes/`** (~20 MB, gerado por `empacotar.py`) não vai para o git; nunca `git add .`
  (o `.gitignore` ainda não tem a linha; pedido em `problemas-front-back.md`).
- **Regra 10** (habilidade do INEP argumentada) não se aplica onde o banco não tem habilidade do INEP:
  2016 3ª aplicação, 2026, 2021 reg D2 Q138, 2015 2ª aplicação (D1 e D2).
- `revisado: true` nas fichas e nos comentários é da professora; a revisão desta sessão não muda o campo.

## Ferramentas desta área

- `scripts/fichas_enem/auditar_habilidade.py [prova ...]`: só lê. Confere código do banco x "Dados do
  INEP", outro Hn citado, paráfrase parecida com outra H e se o argumento usa palavras do enunciado.
  Lê a matriz em `data/matrizes/enem2009.json` ["areas"] (consertado em 19/12). Falsos alarmes
  conhecidos: "ligacao" em MT/física (argumento com números; o script só conta palavras).
- `scripts/fichas_enem/amostra_habilidade.py` (`listar` / `mostrar <ano>`): sorteio fixo, só 2016 em diante.
  Para outros anos foi usado sorteio inline com `random.Random(<ano>)` (8-10 por prova, foco na área que a
  sessão de fichas não revisou).
- `scripts/fichas_enem/auditar_redacao.py [--links]`: só lê. Campos, palavras-chave x tema, fonte e link
  dos repertórios, 5 elementos marcados da intervenção, recados internos. Relatório em
  `docs/status/revisao_auditoria/redacao.md`. `--links` não serve na nuvem (rede bloqueada).
- `scripts/fichas_enem/ver.py <prova-com-hífens> <ini> <fim>`: mostra a questão original com gabarito.
- Prompts reutilizáveis da regra 10: `docs/status/revisao_prompts/` (`prompt_padrao.txt`,
  `prompt_banco200.txt`).

## Como revisar redação (método usado em 2001-2026)

1. `python3 scripts/fichas_enem/auditar_redacao.py` e ler os apontamentos.
2. Ler cada comentário contra a proposta (`data/redacao/propostas/<id>.json`): tema, proposta, instruções e
   os textos motivadores. Números e citações atribuídos aos textos: conferir no arquivo da proposta.
3. Fatos dos repertórios: conhecimento geral; o que for duvidoso, WebSearch (Firecrawl esgotado).
4. Corrigir conforme a regra acima (JSON + `empacotar.py`, ou pedido à sessão de fichas). Registrar aqui.

## Revisão dos comentários de redação 1998-2000 (21/12/2026)

Método de 2001-2026: `auditar_redacao.py` ("ok" nos três), leitura contra a proposta e cada texto motivador, leis
conferidas pelo conhecimento geral. Comentários gerados por `redacao_1998_2006.py`: ajustes pedidos em
`docs/status/fichas.md` (não editei o JSON). Links: nenhum testado (rede bloqueia planalto e tse).

- **1998 (Viver e aprender): 2 ajustes pedidos.** (1) "pedir um título" → "dar um título". (2) Nota ao professor dizia que
  a prova de 1998 não pedia proposta de intervenção; a competência V da matriz 1998-2008 já tratava de "propostas de
  intervenção solidária na realidade" (`data/matrizes/enem1998.json`), então a frase foi reescrita no pedido. Conferidos
  sem erro: canção de Gonzaguinha; CF art. 205 (fins da educação); LDB art. 37 (EJA; o trecho "aprendizagem ao longo da
  vida" é da redação atual, e o comentário diz isso).
- **1999 (Cidadania e participação social): sem ajuste.** Conferidos: tirinha de Henfil (fala e asas no 4º quadro, como
  na transcrição), protagonismo juvenil (texto 2), depoimentos (texto 3), "proposta de ação social" pedida no enunciado;
  CF art. 1º, parágrafo único; Estatuto da Juventude (Lei 12.852, 5/8/2013; 15 a 29 anos; participação nos arts. 4º a 6º).
- **2000 (Direitos da criança e do adolescente): 1 ajuste pedido.** O comentário diz que A.J. vende balas "no semáforo";
  o texto 3 diz "para os motoristas" numa esquina. Conferidos sem erro: charge de Angeli, art. 227 (como no texto 2),
  texto de Dimenstein; ECA (Lei 8.069, 13/7/1990) art. 131 (Conselho Tutelar); LDB art. 4º, I (4 a 17 anos, redação
  atual, e a nota ao professor avisa).
- **Resultado:** 3 comentários revisados, 3 ajustes pedidos à sessão de fichas (2 em 1998, 1 em 2000). Nada publicado.

## Revisão das fichas de 2014 (iniciada em 22/12/2026)

Método de 2015: `auditar_habilidade.py` + amostra lida (`random.Random(2014)`, 8 por prova) + os pontos que a sessão de
fichas pediu para olhar primeiro (`docs/status/fichas.md`, "Para a revisão olhar primeiro (2014)").

- **Regular D1 (`2014_regular_D1_CD1`, 90 fichas): revisada.** Auditor: 0 apontamentos. Lidas 10 contra a questão
  original (Q25, 27, 34, 41, 43, 52, 55, 56, 61, 75; Q34, Q55 e Q61 eram os pontos pedidos). **1 ajuste pedido** à
  sessão de fichas: Q55 distrator B (a conta 12 × 8 × 30 × 6 = 17 280 existe; a ficha diz que não). Conferidos sem erro:
  Q34 (os três pontos do mapa ficam no PA/Xingu, em RO/rio Madeira e no litoral sul do RJ: Belo Monte, Madeira e Angra),
  Q56 (as quatro contas dos distratores refeitas), Q61 (quadro visto: só a árvore 2 tem cera e raiz profunda).
  Verificador: 586 pendências antes e depois.
- **Regular D2 (`2014_regular_D2_CD7`, 95 fichas): revisada.** Auditor: 7 apontamentos "ligacao" (Q145, 149, 173, 174,
  177, 178, 179), o falso alarme conhecido de MT; Q173 lida e o argumento está certo. Lidas 15 contra a questão (Q110,
  112, 117, 123, 126, 128, 129, 137, 140, 141, 152, 157, 159, 160, 173; oito eram os pontos pedidos). **1 ajuste pedido**
  à sessão de fichas: Q141 distrator B (diz que L tem "a maior nota isolada", 39; N tem 40 e P tem 41). Conferidos sem
  erro: Q110 (metalinguagem; a fonte que diz "fática" está fora dos recursos), Q157 (média 0,45 = 55% brancos; a
  ficha está certa contra o Descomplica), Q159 (9 só com covas intercaladas; a ficha explica e diz que o INEP descartou),
  atualidades Q117 (cordel no Iphan, 2018), Q123 (choro no Iphan; samba de roda na Unesco), Q129 (forró no Iphan),
  Q152 (Marco do Saneamento, 90% de esgoto até 2033), todas de conhecimento geral, sem busca. Q128: o banco traz
  "E quando em muitos a não pulsar"; o PDF do INEP traz o mesmo texto (conferido), então nada a corrigir no banco.
- **Reaplicação D1 (`2014_reaplicacao_D1_CD3`, 90 fichas): revisada.** Banco sem habilidade do INEP nesta prova: o
  auditor não tem o que comparar (0 de 90 com habilidade) e a regra 10 não se aplica. Lidas 13 contra a questão
  (Q11, 12, 19, 25, 27, 41, 43, 47, 52, 55, 56, 75, 89; Q11, 12, 19, 47 e 89 eram os pontos pedidos). **1 ajuste
  pedido** à sessão de fichas: Q41, atualidade sobre barcos solares no transporte escolar, não confirmada em busca.
  Conferidos sem erro: Q11 (Rawls; a prova grafa "Hawls" e a ficha avisa), Q12, Q19 e Q89 (fontes que discordam do
  oficial ficaram fora dos recursos), Q47 (refração), Q19 atualidade (26,6% da população em municípios da zona
  costeira, IBGE, Atlas das Zonas Costeiras; conferido em busca), Q43 (mapa visto).
- **Reaplicação D2 (`2014_reaplicacao_D2_CD6`, 95 fichas): revisada, nada a corrigir.** Banco sem habilidade do INEP
  (auditor sem o que comparar). Lidas 9 contra a questão (Q110, 112, 126, 128, 137, 140, 141, 160, 171; Q171 era o ponto
  pedido: a fonte que dá A está fora dos recursos e a conta dá E, 20%). Figuras conferidas: Q110 (Banksy), Q137
  (alternativas), Q141 (tabela e cardápios: 12,2 / 8,4 / 6,9 mg), Q160 (gráfico: 1,43 → 0,63, 56%), Q171 (tabela).
  Títulos de recurso das Q108, 158, 168, 175 e 177: usam o nosso número da questão e o endereço certo; nada a mudar.
- **Terceira D1 (`2014_terceira_D1_CD3`, 90 fichas): revisada, nenhuma ficha a corrigir.** Banco sem habilidade do
  INEP (auditor sem o que comparar). Lidas 9 contra a questão (Q25, 27, 41, 43, 52, 55, 56, 75, 87; Q87 era o ponto
  pedido: a ficha avisa das aminas e segue a lógica da questão, certo). Atualidade da Q25 (STF 2011 e CNJ 2013, união
  e casamento homoafetivos) de conhecimento geral. **Defeito do banco, não da ficha:** Q52 alternativa E grafada
  "I Al ₃" (o certo é AlI₃); pedido à sessão de correção em `docs/status/correcao.md` (item 6).
- **Terceira D2 (`2014_terceira_D2_CD6`, 94 fichas; a Q148 ainda não tem ficha): revisada, nada a corrigir.** Banco
  sem habilidade do INEP. Lidas 11 contra a questão (Q98, 110, 112, 126, 128, 137, 140, 141, 153, 156, 161; Q98, Q110,
  Q153 e Q156 eram os pontos pedidos: as notas ao professor sobre os defeitos da própria prova estão certas). Contas
  refeitas: Q137 (75 e 65 km/h), Q141 (17,1 + 33,4), Q153 (48 − 10 = 38 contra 37,5), Q156 (1,5 h); gráfico da Q140 visto.
- **2014 concluído (22/12):** 6 provas, 554 fichas, 67 lidas. Ajustes pedidos à sessão de fichas: 3 (reg. D1 Q55,
  reg. D2 Q141, reap. D1 Q41). À sessão de correção: 1 (3ª D1 Q52, alternativa E). Pendente fora desta área: a Q148 da
  3ª D2 (gabarito A → E na correção; depois a ficha; depois revisar só ela). Nada publicado.
- **Conferência dos ajustes de 2014 (22/12, depois da revisão):** nenhum aplicado ainda. Reg. D1 Q55 B, reg. D2
  Q141 B e reap. D1 Q41 (atualidade) seguem como antes, sem "pronto" em `fichas.md`; 3ª D1 Q52 E segue "I Al ₃" no
  banco, sem "pronto" em `correcao.md`. Conferir de novo quando as duas áreas marcarem "pronto".

## Revisão das fichas de 2013 (iniciada em 22/12/2026)

Mesmo método de 2014 (`random.Random(2013)`, 8 por prova, mais as fichas com observação ou "dois caminhos").
Prontas pela sessão de fichas: regular D1 e D2, reaplicação D1. Reaplicação D2 ainda em andamento (não revisar antes
de ela terminar).

- **Regular D1 (`2013_regular_D1_CD1`, 90 fichas): revisada, nada a corrigir.** Auditor: 1 "ligacao" (Q89, lida:
  argumento certo). Lidas 13 (Q7, 15, 20, 37, 43, 44, 50, 52, 55, 58, 66, 74, 89). Figuras vistas: Q55 (5 gráficos),
  Q58 (5 estruturas: posições e cis/trans conferidas), Q66 (montagens P e Q). Q43: o banco diz "sudeste da Bahia"
  e o PDF do INEP também (conferido); nada a corrigir no banco.
- **Regular D2 (`2013_regular_D2_CD7`, 95 fichas): revisada, nada a corrigir.** Auditor: 15 "ligacao", quase todas
  em matemática (alarme falso conhecido; lidas Q92-inglês, 140, 143, 151, 159: certas). Lidas 13 (Q92-inglês,
  94-espanhol, 129, 133, 135, 137, 140, 143, 151, 153, 159, 169). Contas refeitas: Q137 (140 ÷ 10 = 14; 120 ÷ 8 =
  15), Q140 (preço B ÷ 0,9), Q143 (16 cm × 250 m × 2 × 5 = 40 km), Q159, Q169 (C(n,6): 250, 291, 346, 336, 420).
  Figuras vistas: Q135, Q137, Q140, Q143, Q151 (as 5 alternativas).
- **Reaplicação D1 (`2013_reaplicacao_D1_CD3`, 90 fichas): revisada, nada a corrigir.** Sem habilidade do INEP;
  auditor 0. Lidas 11 (Q7, 44, 50, 52, 55, 58, 66, 74 sorteadas; Q59, 77, 79 da lista de dúvidas da sessão de
  fichas). Q59: 9/16 × 288 = 162 (B) confere. Q77: figura vista, etapas 1-5 batem com a ficha; a ficha não repete o
  "doença genética" do texto da prova. Q79: ordem N₂, Ar, O₂ por ponto de ebulição, certa. Q66: o "20 cm" da figura é
  centro-ponta do braço, então o binário de 40 cm da ficha está certo.
- **Reaplicação D2 (`2013_reaplicacao_D2_CD6`, 95 fichas): revisada, nada a corrigir.** Sem habilidade do INEP;
  auditor 0. Lidas 15: sorteadas Q94-espanhol (e a Q94-inglês junto), 129, 135, 137, 140, 143, 151, 159; pontos da
  sessão de fichas Q112 (a ficha não cita o livro "Mensagens"), Q161 (70% + 15% de 400 000 = 340 000, gráfico visto),
  Q163 (a ficha admite que a cabeça é curva fechada; gabarito oficial mantido), Q166 (figura vista: as 4 faixas entre
  o quadrado ABCD e os arcos são a menor área), Q177 (os "¿" da figura são as fichas; contagem 1, 2, 4 e fórmula
  n(n+1)/2 + n(n+1) conferidas: 360), Q180 (N = 120 × 150 ÷ 100 = 180). Gráficos das Q140 e Q143 vistos e contas refeitas.
- **2013 concluído (22/12):** 4 provas, 370 fichas, 52 lidas, **nenhum ajuste pedido**. Nada publicado.

## Pontos a conferir relatados nas revisões (não resolvidos; as fichas já registram)

- 2021 reg D1 Q13: banco dá "Impossível" com nota 962 (conferir quando o nível for calculado).
- 2018 reg D1 Q51: argumento ontológico atribuído a Tomás de Aquino (conferir).
- 2023 rea D2 Q113 (tritanomalia): a ficha cita literatura contra o gabarito D, não conferida.
- Sessão 2 (correção), ainda não lançados: 2025 rea D2 Q117 "1 g/mol" e Q170 unidades; Q92 tabela;
  alternativas E coladas à referência; enunciados cortados em 2024 reg D2.

## Pedido da área download: habilidade da matriz antiga com erro no relatório do Inep

Decidir lendo a questão e a descrição da habilidade, só quando 1998-2008 forem importados (lista em
`docs/status/listas/habilidades_1998_2008.json`, chave "duvidosos"):
- 2000: uma destas H18 deve ser H19: Q17, Q29, Q31, Q33.
- 2001: uma destas H8 deve ser H16: Q7, Q13, Q17, Q47.
- 2002: uma destas H2 deve ser H3: Q3, Q12, Q13, Q61.
- 2004: Q22 sem número; ela é H5 ou H16, e uma destas H18 é a outra: Q21, Q23, Q24, Q49.

Também pendente: `auditar_habilidade.py` escolher a matriz pela `habilidade.matriz` da questão quando
entrarem 1998-2008 (`enem1998`) e as habilidades autorais.

## Pedido da área download: atualizar `docs/plano.md` (2016 2ª aplicação) (26/12/2026)
- `docs/plano.md`, linha ~62, diz "**2016 2ª aplicação** (dez., escolas ocupadas): opcional, não importada". Está
  desatualizado: a prova foi extraída e importada em 21/12 (`data/enem/2016/segunda_D1_CD2.json` e
  `segunda_D2_CD7.json`), a back preencheu as notas de CN em 22/12, e ela está **pronta para correção** (pedido já
  enviado à sessão de correção; detalhes no topo de `docs/status/download.md`). Sugestão de texto: "2016 2ª aplicação:
  importada em 21/12; em correção." Ao atualizar, marcar "pronto" aqui.

## Revisão das fichas de Natureza: 2009 D1, 2016 2ª aplicação D1 e 2020 digital D2 (31/12/2026)

Feita pela sessão de fichas (ENEM 3c), a pedido da Roberta, pelo método de 2014: `auditar_habilidade.py`, amostra lida
contra a questão original (`random.Random(<ano>)`, 10 por prova, só na Natureza) e as fichas sem resolução publicada.
Letras conferidas antes, nas páginas do Descomplica (ver `docs/status/fichas.md`). Verificador: 585 pendências antes e
depois; `comentarios.py` com os mesmos 10 erros falsos de outras provas.

- **Auditor:** 2009 sem habilidade do INEP no banco (nada a comparar); 2016: 10 apontamentos "ligacao"; 2020: 4
  apontamentos "ligacao". Lidas Q78 e Q83 (2016): o argumento liga a habilidade à questão; é o falso alarme de contagem
  de palavras.
- **2009 regular D1:** lidas 10 (Q4, 11, 12, 18, 22, 27, 40, 41, 43, 45; tabelas da Q18 e da Q43 e circuito da Q45
  vistos). Conteúdo sem erro. **1 correção:** Q41, atualidade sobre Brumadinho dizia que a identificação "é feita por
  exames de DNA"; o balanço do governo de MG mostra a maioria por digitais (50 de 267 por DNA). Reescrita.
- **2016 2ª aplicação D1:** lidas 12 (Q50, 53, 54, 56, 64, 66, 76, 78, 79, 83 sorteadas; Q51, sem página, e Q52, anulada;
  figuras da Q50, Q52, Q53 e Q66 vistas). Conteúdo sem erro. **1 correção:** Q53, atualidade dizia que em 2022 a DART
  "lançou uma sonda"; a sonda foi lançada no ano anterior e colidiu com Dimorphos em setembro de 2022. Reescrita.
- **2020 digital D2:** lidas 11 (Q101, 102, 114, 117, 119, 120 relidas contra a questão e as figuras; Q126, sem página,
  quadro visto; Q121, 125, 131, 135 sorteadas, mas escritas por esta mesma sessão hoje, com as figuras conferidas na
  escrita: releitura não independente). Conteúdo sem erro. **1 correção:** Q114, atualidade atribuía à série de operações
  do MP-RS (2013) leite com soda cáustica e água oxigenada; as notícias do MP-RS falam em água, ureia e formol. Reescrita.
- **Atualidades com lei, data ou número conferidas em busca (31/12):** Dolly (1996), James Webb (lançado em 2021),
  Margulis (artigo de 1967), Protocolo de Montreal (1987), Lei 12.305/2010 (prazo de 2014 para o fim dos lixões),
  farinhas com ferro e ácido fólico (obrigatório desde 2004) — conferem; Brumadinho, DART e Leite Compen$ado corrigidas.
- **Falta:** releitura independente das 2020 Q121-135 (escritas hoje); atualidades das fichas não sorteadas continuam
  na lista de `docs/status/fichas.md` para a Roberta conferir; revisão completa da Roberta antes de publicar.
