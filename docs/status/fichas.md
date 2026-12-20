## Pedido da redação (18/12/2026): comentários de redação passam para esta sessão
- Desde 18/12/2026 a sessão de fichas escreve os comentários das propostas de redação; a redação só baixa
  e confere as propostas.
- Formato e regras: `docs/redacao.md`, seção 5 (arquivo `data/redacao/comentarios/<id>.json`, com
  `revisado: false`; repertórios com fonte e link vistos em busca). Depois de gravar, rode
  `python3 scripts/redacao/empacotar.py` para atualizar `data/redacao/redacao.js`.
- Prontos: 2026 a 2015 (24). **Falta comentar:** 2014, 2013, 2012, 2011 e 2010 (regular e reaplicação) e 2009 (só regular),
  mas só depois que a sessão de correção revisar as propostas (pedido em `docs/status/correcao.md`).
- 2015 foi comentado antes da revisão: se a correção mudar algo de conteúdo, ajuste o comentário.

# Situação: sessão fichas

- 10/12/2026: 2016 com ~122 fichas sem link de resolução (regular D1 38, regular D2 10, 3ª aplicação D1 30 e D2 44). Fazer primeiro.
- 13/12/2026: **2016: links completos.** As 122 fichas sem link ganharam resolução publicada:
  - regular D1: 38 (Descomplica; várias com Agatha, Assaad, Profez);
  - regular D2: 10 (Descomplica);
  - 3ª aplicação D1: 30 (Assaad; Agatha em Q38, Q42, Q50);
  - 3ª aplicação D2: 44 (Assaad; Agatha em Q134, Q165).
  Todas as URLs conferidas por script nos resultados de busca. Regra 10 aplicada nas 48 fichas
  regulares mexidas (`scripts/fichas_enem/regra10/2016_regular_D{1_CD1,2_CD7}.json`). As outras
  fichas regulares de 2016 seguem sem o argumento da regra 10 (sessão 4).
  Divergências de gabarito: nenhuma. Observações: 3ª aplic. D2 Q156 (a página da Assaad cita C e E,
  conclui E = gabarito) e Q164 (a Assaad parece trocar os eixos; letra D certa).
- Aguardando 2015 "corrigido" em `docs/status/correcao.md`.
- 14/12/2026: **Decisão (14/12/2026): o nível de dificuldade é calculado no final.**
  1) Ninguém recalcula nem corrige o nível das fichas até entrarem os anos que faltam
     (2014, 2011, 2010 e 2009). As outras partes das fichas seguem normalmente.
  2) Com o banco completo, `calibrar()` (`scripts/gerar_banco.py`) roda uma vez e os cortes
     das 7 faixas são gravados num arquivo fixo do repositório. Daí em diante `nivel()` usa
     esses cortes fixos e não recalcula a régua, nem para anos novos.
  3) Só então o parágrafo de nível das fichas ("Dados do INEP") é gerado, uma vez.
  (registro em `docs/plano.md`, seção 4).
- 14/12/2026: notas que só estavam na conversa:
  - plataformaassaad.com.br é bloqueado pelo proxy desta sessão (403): as 74 páginas `?p=` não foram
    abertas, só conferidas nos resultados de busca. 3ª aplic. D1 Q25: a página da Assaad cita
    "Argentina"; não aberta, conferir se for revisar.
  - Regular D1 Q43 (gabarito D): um post do Estratégia alega ambiguidade; não usado como fonte.
  - Rodar de novo os lotes `r2016*` reproduz os JSON atuais (0 diferenças nas 4 provas em 13/12),
    então rodar não desfaz revisões.
  - 2015 já está "pronto para correção" em `download.md` (14/12), mas ainda não "corrigido".
    Quando estiver: 4 subagentes (1 por prova, ~45 buscas), scripts `r2015{reg,rea}_D{1,2}_*.py`
    no padrão de 2016/2017, regra 10 via `regra10/<prova>.json`, contas em Python,
    `comentarios.py` com saída 0, commit só dos meus arquivos.
- 18/12/2026: **2015 2º dia: fichas escritas** (2 subagentes, 1 por prova; `comentarios.py` 0 erro).
  - 2ª aplicação D2 (CD13): 95 fichas, scripts `r2015rea_D2_*`. Sem habilidade do INEP (sem regra 10 nem
    "Dados do INEP"). Links: Descomplica nas 95 (chama de "Segunda Aplicação, caderno cinza"), Assaad 34, Agatha 1.
  - Regular D2 (CD7): 95 fichas, scripts `r2015reg_D2_*`. Regra 10 escrita direto nos lotes (`regra10.py checar`:
    95 ok); sem arquivo `regra10/2015_regular_D2_CD7.json` (não é preciso). "Dados do INEP" só com a habilidade.
    Q157 só com link da Assaad. 17 fichas com link sem a letra visível na busca (95-esp, 105, 107, 109-112, 126,
    129, 131, 154, 161, 169, 176-178, 180): resolvidas por dois caminhos.
  - Nenhum nível de dificuldade escrito (decisão de 14/12). Nenhuma divergência de gabarito.
  - Distratores sem origem achada (ficha diz isso): rea Q137, 143, 147, 148, 150, 151 (três = certo − 4,5),
    157, 160, 161, 171, 175; reg Q136, 139, 141, 144, 147, 149, 155, 156, 158-160, 162-165, 168, 169, 171, 174.
  - A conferir na figura: reg Q164 (9 poltronas, número das resoluções), Q153 (faixas do triângulo).
  - **Falta:** minha revisão independente das contas de MT (Q136-180 das 2 provas) e amostra de LC;
    depois, 1º dia (regular D1 CD1 e 2ª aplicação D1 CD9), 2 subagentes.
- 18/12/2026: **Pausa para /clear. Nada em andamento** (os 2 subagentes do 2º dia terminaram; tudo commitado e no GitHub).
  - **Pergunta pendente para a dona:** fazer agora a revisão independente das contas de Matemática do 2º dia
    de 2015 (Q136-180 da regular D2 CD7 e da 2ª aplicação D2 CD13; ~30-60 min) ou ir direto para o 1º dia?
    Recomendação: revisar antes (é onde a revisão de anos anteriores achou erros, sempre nos distratores).
  - Como revisar: `python3 scripts/fichas_enem/ver.py 2015-regular-D2-CD7 136 180` + ler `correta`/`distratores`
    no JSON; refazer cada conta em Python; corrigir no lote `r2015{reg,rea}_D2_loteNN_*.py` e rodar o lote
    (os de 2015 ainda não têm correção gravada direto no JSON, então rodar o lote é seguro); depois
    `python3 scripts/comentarios.py` (saída 0) e commit. Ver também Q151 rea (4,5) e figuras reg Q153/Q164.
  - Depois: 1º dia (regular D1 CD1 e 2ª aplicação D1 CD9), 2 subagentes com o mesmo briefing do 2º dia
    (sem nível de dificuldade; Firecrawl esgotado → WebSearch; sem commit pelos subagentes).
- 18/12/2026: **Nova função: comentários das redações.** Além das fichas das questões, esta sessão
  escreve os comentários das redações (`data/redacao/comentarios/`, no formato de `docs/redacao.md`).
  Regras: só os anos cujas propostas a correção (ENEM 2) revisou e **liberou** em
  `docs/status/correcao.md`; nada antes disso; nada publicado sem o sim da Roberta. A redação (ENEM 5)
  só baixa propostas e não comenta mais.
  - Situação em 18/12 (atualizada à noite): a correção **liberou 2007 a 2026** (37 propostas; ver
    `correcao.md`, linha de 18/12). Nenhuma proposta mudou, então os 24 comentários existentes
    (2015 a 2026, todos `revisado: false`) não precisam ser refeitos por causa da revisão.
  - **Próximo passo (retomar aqui):** escrever os comentários que faltam, 13 propostas:
    2007, 2008, 2009 e 2010 a 2014 (regular e reaplicação; 2007-2009 só regular). Formato e regras em
    `docs/redacao.md`; comparar com um comentário pronto (ex.: `data/redacao/comentarios/2015_regular.json`).
    Em 2008 o tema é resumo nosso (a prova não tem tema escrito): o comentário deve deixar isso claro.
    Não publicar nada; a revisão dos comentários é etapa seguinte (ordem de trabalho do CLAUDE.md).
  - Pendente de outra área: a ENEM 5 (redação) ainda precisa ser avisada de que não comenta mais
    (pedido feito à sessão que mandou a mudança; não editei `redacao.md`, que é dela).
- 18/12/2026 (fim do dia, antes do /clear): **nada em andamento, tudo commitado.** Duas frentes abertas,
  esperando a Roberta escolher a ordem: (a) a pergunta pendente acima (revisar as contas de MT do 2º dia
  de 2015 e depois fichas do 1º dia de 2015, ainda não escritas); (b) os 13 comentários de redação
  que faltam (2007-2014).

- 18/12/2026 (correção): propostas de redação de **2007 a 2026 revisadas e liberadas para comentar** (ver `docs/status/correcao.md`). Nenhuma mudou de conteúdo, então os comentários de 2015 não precisam ser refeitos por causa da revisão. Atenção em 2008: o tema é resumo nosso (a prova não tem tema escrito).

- 18/12/2026: **Revisão independente das contas de MT do 2º dia de 2015: concluída** (Q136-180 das duas provas;
  cada conta refeita em Python e cada figura com dados conferida).
  - Regular D2 (CD7): 1 erro. Q153: a ficha dizia que no hexágono os carboidratos ficam com 50%; pela figura
    são 3,5 de 6 triângulos (≈ 58%), gorduras ≈ 33%, proteínas ≈ 8%. Corrigido (lote07). Resposta C não mudou.
    Melhoria: Q143 alternativa A (20,70 = média do 3º e 4º valores) (lote06).
  - 2ª aplicação D2 (CD13): 0 erro. Q151 (três distratores = certo − 4,5): origem segue não achada; texto mantido.
  - Pontos que estavam "a conferir na figura": reg Q164 (9 poltronas livres: confere) e Q153 (faixas do triângulo
    1/9, 3/9, 5/9: confere; o erro estava no hexágono).
  - **Próximo passo:** fichas do 1º dia de 2015 (regular D1 CD1 e 2ª aplicação D1 CD9), 2 subagentes com o mesmo
    briefing do 2º dia. Outra frente aberta: os 13 comentários de redação (2007-2014).
- 18/12/2026 (correção): proposta de redação de **2006 (regular) revisada e liberada para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança. Os textos não são numerados na prova (1-4 é numeração nossa) e a descrição da foto do texto 2 é nossa.

- 18/12/2026: **2015 1º dia, regular D1 (CD1): fichas Q1-20 escritas**, sem subagentes (a Roberta não pediu).
  - Scripts: `scripts/fichas_enem/r2015reg_D1_comum.py` (links entram por `registrar()` em cada lote) e
    `r2015reg_D1_lote01_Q001_010.py`, `r2015reg_D1_lote02_Q011_020.py`. `comentarios.py`: 0 erro.
  - Regra 10 escrita direto nos lotes (`hab()` confere o código). Sem nível de dificuldade (decisão de 14/12).
  - Links: Descomplica nas 20; Assaad em 16; Agatha em 5. Sem letra visível na busca (resolvidas por dois
    caminhos): Q15, Q17, Q18, Q20. Nenhuma divergência de gabarito confirmada. Q6: um resumo de busca
    atribuiu a letra E à Assaad (página bloqueada, não confirmado); a ficha registra isso.
- 20/12/2026 (correção) · **pedido da Roberta:** 2011 2ª aplicação D2 Q163 teve o gabarito trocado de B (oficial) para **D** (1/4: mesma altura e raio dobrado → volume 4 vezes maior; razão C₁/C₂ = 1/4). No comentário dessa questão, explicar ao aluno que o gabarito oficial do INEP era B, que a conta dá D e que o INEP descartou o item da nota. Ainda não há ficha dessa prova; vale quando ela for comentada.
- 20/12/2026: **2014 regular D1: fichas Q21-30 escritas** (`r2014reg_D1_lote03_Q021_030.py`). `comentarios.py`: 0 erro.
  - Links: Descomplica nas 10; Assaad só em Q22, 25, 27, 29 (neste bloco os `?p=` não seguem sequência; só entrou endereço com o
    número da questão ou com o resumo da Assaad na busca); Agatha em Q23, 24, 28. Nenhuma divergência de gabarito.
  - Figuras conferidas: Q25 (afresco de Rafael), Q26 (mapa de deslocamento pendular da RMBH).
- 20/12/2026: **2014 regular D1: fichas Q31-40 escritas** (`r2014reg_D1_lote04_Q031_040.py`). `comentarios.py`: 0 erro.
  - Links: Descomplica nas 10; Assaad em Q32-40 (`?p=27627`...`27619`, em sequência; Q31 fora da sequência, não usado); Agatha em
    Q31, 39, 40. Nenhuma divergência de gabarito. Figuras conferidas: Q34, 36, 37, 38.
  - Q34: os três pontos (PA, RO, litoral sul do RJ) foram lidos como usinas (Belo Monte, rio Madeira, Angra); o Descomplica
    confirma "RJ, RO e PA, áreas produtoras de energia", mas não nomeia as usinas. Conferir na revisão.
- 20/12/2026: **2014 regular D1: fichas Q41-50 escritas** (`r2014reg_D1_lote05_Q041_050.py`; Q41-45 CH, Q46-50 CN).
  `comentarios.py`: 0 erro.
  - Links: Descomplica nas 10; Assaad nas 10 (Q42-50 em sequência `?p=27648`...`27640`; Q41 `?p=27638` confirmado pelo resumo);
    Agatha em 9 (falta só Q42). Nenhuma divergência de gabarito. Figuras conferidas: Q45 (charge de Agostini), Q48 (ciclo do cloro).
  - Conta refeita em Python: Q46 (haste de aço, +10 °C → período 0,006% maior, ~5 s/dia).
- 20/12/2026: **2014 regular D1: fichas Q51-60 escritas** (`r2014reg_D1_lote06_Q051_060.py`, CN). `comentarios.py`: 0 erro.
  - Links: Descomplica, Assaad e Agatha nas 10. Nenhuma divergência de gabarito. Figuras conferidas: Q54, 55, 57, 59.
  - Contas refeitas em Python: Q54 (soma dos saturados), Q55 (12 L/min × 960 min; distratores), Q56 (reduções entre os pares de
    teores; E = S10), Q57 (Req R/2 × 3R/2; tensão na lâmpada 1 V × V/3), Q59 (ddp Sn +0,16 V).
  - Q55 B (17 280): uma resolução na busca dizia "18 L/min em 8 mca", mas o gráfico dá ~13,7; a ficha diz que nenhum erro comum
    explica bem esse valor (regra 6).
- 20/12/2026: **2014 regular D1: fichas Q61-70 escritas** (`r2014reg_D1_lote07_Q061_070.py`, CN). `comentarios.py`: 0 erro.
  - Links: Descomplica, Assaad e Agatha nas 10. Nenhuma divergência de gabarito. Figuras conferidas: Q61, 62, 63, 64 (6 desenhos),
    65 (5 grupos), 69.
  - Contas refeitas em Python: Q64 (quantidade de movimento e energia em D e E), Q68 (30° → 20,9° e 15,3°), Q70 (pH 4).
  - Q61 (dificílima): a escolha entre árvores 2 e 5 depende de "cera = Cerrado, espinhos = semiárido"; conferir na revisão.
- 20/12/2026: **2014 regular D1: fichas Q71-80 escritas** (`r2014reg_D1_lote08_Q071_080.py`, CN). `comentarios.py`: 0 erro.
  - Links: Descomplica e Assaad nas 10 (Assaad `?p=` com título "Questão NN, caderno azul" na busca); Agatha em Q73, 76, 78, 79, 80
    (Q74: página do Agatha com título e endereço trocados; não usada). Nenhuma divergência de gabarito.
  - Figuras conferidas: Q71, 72, 74 (heredograma recontado), 79, 80. Contas: Q76 (Wien, ~9,3 µm), Q79 (25 L; 55 = II+III ou I+V).
- 20/12/2026: **2014 regular D1 (CD1): 90 fichas prontas** (lote 9 `r2014reg_D1_lote09_Q081_090.py`). `comentarios.py`: 0 erro.
  Todas `revisado: false`, sem nível de dificuldade, com regra 10. Nada publicado.
  - Lote 9: Descomplica e Assaad (`?p=28693`...`28684`) nas 10; Agatha em 9 (falta Q85). Nenhuma divergência de gabarito.
    Contas refeitas: Q83 (20 e 40 mg/kg; 0,07-0,09 mg/L), Q88 (0,9 × 136 = 122,4; distratores 64, 108 = 0,9 × 120, 136, 245 = 0,9 × 272).
  - Prova inteira: nenhuma divergência de gabarito em 90 questões; varredura sem recados internos no texto do aluno.
  - **Para a revisão olhar primeiro:** Q34 (usinas nomeadas a partir de pontos sem legenda), Q61 (árvore 2 × 5), Q55 B (origem do 17 280
    não identificada; a ficha diz isso).
- 20/12/2026: **2014 regular D2 (CD7): fichas de língua estrangeira escritas** (Q91-95, inglês e espanhol = 10 fichas).
  Scripts: `scripts/fichas_enem/r2014reg_D2_comum.py` (cópia do D1 com `_qid`/`rotulo` aceitando "91-ingles"; prefixos `d14d2`...)
  e `r2014reg_D2_lote01_Q091_095_LE.py`. `comentarios.py`: 0 erro. Descomplica e Assaad nas 10; sem Agatha. Nenhuma divergência.
  - Lote 2 (Q96-105): `r2014reg_D2_lote02_Q096_105.py`. Descomplica e Assaad (`?p=29441`...`29455`, título genérico; o resumo
    da busca confirma o conteúdo) nas 10; Agatha em 96, 101, 102, 103. Nenhuma divergência de gabarito. Chaves gravadas como
    texto (`str(k)`): `salvar()` não ordena chaves int misturadas com "91-ingles".
  - Lote 3 (Q106-115): `r2014reg_D2_lote03_Q106_115.py`. Descomplica e Assaad nas 10 (110 e 111 com endereço
    `questao-NNN-caderno-azul-do-enem-2014/`); Agatha em 106, 108, 109, 113, 114. Nenhuma divergência de gabarito.
    Q110: a resolução do Agatha diz "função fática" (as outras dizem metalinguística); ficou fora dos recursos, com nota ao professor.
  - Lote 4 (Q116-125): `r2014reg_D2_lote04_Q116_125.py`. Descomplica e Assaad nas 10; Agatha em 119, 121, 124.
    Q116: página do Descomplica sem a letra visível (`sem_letra`); um resumo de busca sugeria C, mas o gabarito oficial é D
    (impacto social × ganho técnico), e a ficha explica a diferença. Nenhuma divergência nas demais.
  - Lote 5 (Q126-135): `r2014reg_D2_lote05_Q126_135.py`. Descomplica e Assaad nas 10; Agatha em 126, 127, 128.
    Nenhuma divergência de gabarito. Q126 foi descartada da nota pelo INEP (TRI não convergiu): nota ao professor na ficha.
    Linguagens do D2 completa (Q91-135, 55 fichas). Conferi as paráfrases de habilidade das 55 contra o banco: todas fiéis.
  - Lote 6 (Q136-145, Matemática): `r2014reg_D2_lote06_Q136_145.py`. Descomplica e Assaad nas 10; sem Agatha.
    Contas refeitas em Python; nenhuma divergência de gabarito. Distratores sem origem identificada (a ficha diz isso):
    Q136 B (3,5), Q137 A (1,14) e E (1,80); Q137 D (1,70) explicado como provável 1,90 − 0,20.
  - Lote 7 (Q146-155): `r2014reg_D2_lote07_Q146_155.py`. Descomplica e Assaad nas 10; contas refeitas em Python; nenhuma
    divergência de gabarito. Distratores sem origem identificada (a ficha diz isso): Q147 B, C, E; Q149 A, D; Q150 B; Q151 C;
    Q153 C, D, E; Q155 C, D, E.
  - Lote 8 (Q156-165): `r2014reg_D2_lote08_Q156_165.py`. Descomplica e Assaad nas 10; Agatha em 156 e 165. Contas refeitas
    em Python; nenhuma divergência de gabarito. Q159 descartada da nota pelo INEP (TRI não convergiu); a grade quadrada dá 6
    (fora das alternativas) e o gabarito 9 só sai com covas intercaladas, explicado na ficha. Distratores sem origem
    identificada: Q159 A, B, E; Q162 D; Q163 A; Q164 C, E; Q165 B, E.
  - Lote 9 (Q166-175): `r2014reg_D2_lote09_Q166_175.py`. Descomplica nas 10 (Q173 sem a letra visível: `sem_letra`) e
    Assaad em 9 (sem Q173). Contas refeitas em Python; nenhuma divergência de gabarito. Distratores sem origem identificada:
    Q167 A, B, C, D (nenhuma conta encontrada); Q169 A, B; Q170 B, C; Q175 B.
  - Lote 10 (Q176-180): `r2014reg_D2_lote10_Q176_180.py`. Descomplica e Assaad nas 5; contas refeitas; nenhuma divergência.
    Distratores sem origem identificada: Q179 A, C, D.
  - **Prova inteira (D2): 95 chaves = 100 fichas** (Q91-95 em inglês e espanhol). Nenhuma divergência de gabarito; varredura
    sem recados internos no texto do aluno. Q126 e Q159 descartadas da nota pelo INEP (nota ao professor nas fichas).
  - **Para a revisão olhar primeiro:** Q110 (resolução do Agatha diz "fática"; fora dos recursos), Q116 e Q173 (`sem_letra`),
    Q159 (gabarito 9 só com covas intercaladas), Q157 (resolução do Descomplica diz "mais pretos", contra a conta),
    distratores sem origem listados por lote acima; atualidades escritas de memória a conferir: Q123 (choro no Iphan),
    Q117 (cordel patrimônio em 2018), Q129 (forró no Iphan), Q152 (meta do Marco do Saneamento).
- 20/12/2026: **2014 reaplicação (2ª aplicação/PPL) D1 (CD3): lote 1 (Q1-10, Humanas)**. Prova corrigida em 14/12
  (`docs/status/correcao.md`). Sem dados do INEP no banco (sem habilidade nem dificuldade), como a 2ª aplicação de 2015.
  Scripts: `scripts/fichas_enem/r2014rea_D1_comum.py` (cópia do comum de 2015 rea, prefixos `14r1`) e
  `r2014rea_D1_lote01_Q001_010.py`. Descomplica ("prova cinza do primeiro dia do Enem 2014 Segunda Aplicação") e Assaad
  ("caderno branco (3) do ENEM 2014 PPL") nas 10, com a mesma numeração do banco; Agatha em 2 e 4. Nenhuma divergência.
  - Lote 2 (Q11-20): `r2014rea_D1_lote02_Q011_020.py`. Descomplica nas 10; Assaad em 9; Agatha em 13, 19, 20. Nenhuma
    divergência com o gabarito oficial, mas duas resoluções discordam e ficaram fora dos recursos (nota ao professor):
    Q12 (Agatha diz A; oficial D) e Q19 (Assaad diz A; oficial C). Q11: a prova grafa "Hawls" (a ficha corrige para Rawls).
  - Lote 3 (Q21-30): `r2014rea_D1_lote03_Q021_030.py`. Descomplica e Assaad nas 10; Agatha em 24, 25, 26. Nenhuma divergência.
  - **Erro corrigido (lotes 1 e 2):** `registrar(1, ...)` com número e `recs("1")` com texto, então os links não entravam e as
    20 fichas diziam "sem resolução publicada". Agora `registrar("1", ...)`; os 3 lotes foram rodados de novo e as 30 fichas
    conferidas (recursos e frase de fonte). **Usar sempre chave em texto nos lotes `r2014rea_*`.**
  - Varredura de todos os arquivos de fichas por recursos vazios: 2015 rea sem o problema; aparecem 2017 rea D2 (1), 2017 reg
    D1 (1), 2019 rea D1 (1) e 2021 rea D2 (20 de 90) com `recursos` vazio. Não investigado; conferir se é falta de resolução
    publicada (aceitável) ou o mesmo erro de chave.
  - Lote 4 (Q31-40): `r2014rea_D1_lote04_Q031_040.py`. Descomplica e Assaad nas 10; nenhuma divergência. Conferido: as 40
    fichas têm recursos e frase de fonte certa. Humanas (Q1-45) termina no lote 5 (Q41-45), seguido de Natureza.
  - Lote 5 (Q41-50): `r2014rea_D1_lote05_Q041_050.py`. Humanas completa (Q1-45); Natureza começou (Q46-50). Descomplica e
    Assaad nas 10; Agatha em 48. Nenhuma divergência. Q47: o Descomplica fala em "reflexão total"; a ficha explica que a causa
    é a refração nas camadas de ar (gabarito A) e registra isso para o professor. 50 fichas conferidas (recursos e fonte).
  - Lote 6 (Q51-60): 10 fichas (Natureza), `r2014rea_D1_lote06_Q051_060.py`. Todas com Descomplica e Assaad, sem divergência de gabarito. Q57: origens dos distratores refeitas em Python (59, 493, 987, 2 960). Verificador: 4885 fichas, 0 erro.
  - Lote 7 (Q61-70): 10 fichas (Natureza), `r2014rea_D1_lote07_Q061_070.py`. Todas com Descomplica e Assaad (Q67 também Agatha), sem divergência de gabarito. Distratores sem conta identificada: Q63 E (5,01) e Q66 D (1 632). Verificador: 4895 fichas, 0 erro.
  - Lote 8 (Q71-80): 10 fichas (Natureza), `r2014rea_D1_lote08_Q071_080.py`. Todas com Descomplica e Assaad (Q72 e Q76 também Agatha), sem divergência de gabarito. Distratores sem conta identificada: Q73 B (0,17 Ω) e Q79 C e D (0,40 e 0,50 m/s). Verificador: 4905 fichas, 0 erro.
  - Lote 9 (Q81-90): 10 fichas (Natureza), `r2014rea_D1_lote09_Q081_090.py`. Q89: a página do Descomplica apareceu com a letra A, embora a explicação aponte o nitrato de amônio (C oficial); ficou só a Assaad. Distratores sem conta identificada: Q84 E. Verificador: 4915 fichas, 0 erro.
  - **2014 reaplicação D1 completo: 90 fichas.**
- **2014 reaplicação, 2º dia (CD6):** comum `r2014rea_D2_comum.py` (prefixos 14r2; chaves sempre em texto, "91-ingles", "96").
  - Lote 1 (Q91-95, inglês e espanhol): 10 fichas, `r2014rea_D2_lote01_Q091_095_LE.py`. Todas com Descomplica e Assaad, sem divergência de gabarito. Verificador: 4925 fichas, 0 erro.
  - Lote 2 (Q96-105): 10 fichas, `r2014rea_D2_lote02_Q096_105.py`. Todas com Descomplica e Assaad (Q100 também Agatha), sem divergência de gabarito. Q105: a página do Descomplica aparece sem número na busca ("Questão da prova azul"), com este enunciado e a opção C. Verificador: 4935 fichas, 0 erro.
  - Lote 3 (Q106-115): 10 fichas, `r2014rea_D2_lote03_Q106_115.py`. Todas com Descomplica e Assaad (Q106, Q107, Q108 e Q112 também Agatha), sem divergência de gabarito. Q108: o título da página do Descomplica diz "Questão 107", mas o endereço e o texto são os da Q108 (letra A). Verificador: 4945 fichas, 0 erro.
  - Lote 4 (Q116-125): 10 fichas, `r2014rea_D2_lote04_Q116_125.py`. Todas com Descomplica e Assaad (Q117 e Q125 também Agatha). Q119: o resumo da página do Descomplica não deixou clara a letra; ficha com `sem_letra` (resposta refeita por dois caminhos). Q123: a página do Descomplica aparece sem número na busca, com este texto e a letra A. Verificador: 4955 fichas, 0 erro.
  - Lote 5 (Q126-135): 10 fichas, `r2014rea_D2_lote05_Q126_135.py`. Linguagens completa (Q91-135). Todas com Descomplica e Assaad (Q128 também Agatha), sem divergência de gabarito. Q130: a página do Descomplica aparece sem número na busca, com este enunciado e a letra B. Verificador: 4965 fichas, 0 erro.
  - Lote 6 (Q136-145): 10 fichas, `r2014rea_D2_lote06_Q136_145.py`. Todas com Descomplica e Assaad, sem divergência de gabarito; contas conferidas em Python. Distratores sem conta identificada: Q139 A e C, Q144 C, Q145 B e C. Verificador: 4975 fichas, 0 erro.
  - Lote 7 (Q146-155): 10 fichas, `r2014rea_D2_lote07_Q146_155.py`. Todas com Descomplica e Assaad, sem divergência de gabarito; contas conferidas em Python. Distratores sem conta identificada: Q147 B, Q148 E, Q149 C, Q150 E, Q153 E, Q155 B, C e E. Verificador: 4985 fichas, 0 erro.
  - Lote 8 (Q156-165): 10 fichas, `r2014rea_D2_lote08_Q156_165.py`. Todas com Descomplica e Assaad, sem divergência de gabarito; contas conferidas em Python. Q158: o título da página do Descomplica diz "Questão 157", mas o endereço e o texto são os da Q158. Distratores sem conta identificada: Q157 C, D e E; Q159 B, C e D; Q161 A; Q165 A, B e E. Verificador: 4995 fichas, 0 erro.
  - Lote 9 (Q166-175): 10 fichas, `r2014rea_D2_lote09_Q166_175.py`. Contas conferidas em Python. Q171: a página do Descomplica apareceu com a letra A, embora a conta dela chegue a 20% (E oficial); ficou só a Assaad. Q173: só Descomplica (Assaad não apareceu na busca). Q168 e Q175: títulos das páginas do Descomplica com número trocado (167 e 172), endereço e texto corretos. Distratores sem conta identificada: Q166 B e C; Q167 C; Q168 C; Q170 A; Q172 B e C; Q174 A, B, D e E; Q175 A e C. Verificador: 5005 fichas, 0 erro.
  - Lote 10 (Q176-180): 5 fichas, `r2014rea_D2_lote10_Q176_180.py`. Todas com Descomplica e Assaad; contas conferidas em Python. Q177: título da página do Descomplica com número trocado (176), endereço e texto corretos. Distrator sem conta identificada: Q177 A. Verificador: 5010 fichas, 0 erro.
  - **2014 reaplicação D2 completo: 95 chaves (100 fichas com inglês e espanhol).**
- **2014 terceira aplicação, 1º dia (CD3):** comum `r2014ter_D1_comum.py` (só Assaad e Agatha; o Descomplica não cobre a 3ª aplicação).
  - Lote 1 (Q1-10, Humanas): `r2014ter_D1_lote01_Q001_010.py`. Assaad em todas; Agatha em 4, 6 e 10. Q7: letra não vista no resumo da Assaad (`sem_letra=True`).
  - Lote 2 (Q11-20, Humanas): `r2014ter_D1_lote02_Q011_020.py`. Assaad em todas; Agatha na 17 (título do Agatha com número 13, texto igual). Q13 e Q19: letra não vista nos resumos (`sem_letra=True`); na Q13 usei o endereço por extenso, porque o `?p=40193` aparece com título de propaganda.
  - Lote 3 (Q21-30, Humanas): `r2014ter_D1_lote03_Q021_030.py`. Assaad em todas, com a mesma letra do gabarito; Agatha na 27 (título do Agatha com número 08, texto igual).
  - Lote 4 (Q31-40, Humanas): `r2014ter_D1_lote04_Q031_040.py`. Só Assaad (Agatha não apareceu nas buscas). Q37, Q39 e Q40: letra não vista nos resumos (`sem_letra=True`).
  - Lote 5 (Q41-50: 41-45 Humanas, 46-50 Natureza): `r2014ter_D1_lote05_Q041_050.py`. Só Assaad. Q45: dois resumos da mesma página se contradizem sobre a alternativa C (`sem_letra=True`).
  - Lote 6 (Q51-60, Natureza): `r2014ter_D1_lote06_Q051_060.py`. Só Assaad, todas com a mesma letra do gabarito.
  - Lote 7 (Q61-70, Natureza): `r2014ter_D1_lote07_Q061_070.py`. Só Assaad, todas com a mesma letra do gabarito.
  - Lote 8 (Q71-80, Natureza): `r2014ter_D1_lote08_Q071_080.py`. Só Assaad. Q78: o resumo da página parecia marcar D (gabarito C); ficou `sem_letra=True`.
  - Lote 9 (Q81-90, Natureza): `r2014ter_D1_lote09_Q081_090.py`. Só Assaad. Q83 e Q85: letra não vista nos resumos (`sem_letra=True`). Q87: a ficha avisa que carnes em decomposição também podem formar aminas (básicas), mas a questão parte da formação de ácidos.
  - **2014 terceira aplicação D1 completo: 90 fichas.**
- **2014 terceira aplicação, 2º dia (CD6):** comum `r2014ter_D2_comum.py` (só Assaad, "caderno cinza ... terceira aplicação 2° Dia"; chaves "91-ingles" etc.).
  - Lote 1 (Q91-95, inglês e espanhol): `r2014ter_D2_lote01_Q091_095_LE.py`. Assaad em todas; sem letra visível em 91, 93 e 95 (inglês) e 92, 93 e 94 (espanhol). Vários textos de espanhol desta aplicação já tinham saído em provas PPL de 2012 e 2013 (os sites de resolução mostram as duas versões).
  - Lote 2 (Q96-105, Linguagens): `r2014ter_D2_lote02_Q096_105.py`. Assaad em todas; Agatha em 96 e 98. Sem letra visível em 97, 99, 101, 102 e 104. Artes usa a disciplina "Artes" (como na reaplicação), não "Língua Portuguesa".
  - **Retomar aqui:** lote 3 (Q106-115) com `python3 scripts/fichas_enem/ver.py 2014-terceira-D2-CD6 106 115`.
