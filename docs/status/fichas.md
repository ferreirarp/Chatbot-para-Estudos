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
  - **Retomar aqui:** lote 3 (Q21-30) com `python3 scripts/fichas_enem/ver.py 2015-regular-D1-CD1 21 30`;
    buscar "prova azul do primeiro dia do Enem 2015" + trecho do enunciado (o Descomplica aparece quase sempre).
    Depois Q31-45 (CH) e Q46-90 (CN); em seguida a 2ª aplicação D1 (CD9), com comum próprio.

- 19/12/2026: **2015 regular D1 (CD1): 90 fichas prontas** (Q1-20 nesta sessão; Q21-90 por 1 subagente, autorizado
  pela Roberta, lotes `r2015reg_D1_lote03` a `lote09`). `comentarios.py`: 0 erro. Sem nível de dificuldade.
  - Links: Descomplica e Assaad em todas as Q21-90 (letra visível); Agatha na maioria (Q89 sem Agatha: o endereço
    visto era de 2012). Divergência: só aparente na Q61 (resumo da Assaad com marca na A, raciocínio na D; ficha segue D).
  - Minha revisão: refeitas em Python as contas das Q49, 50, 53, 55, 64, 65, 70, 71, 76, 81, 82, 84 (resolução e
    distratores) e conferidas as figuras de Q50, 65, 81, 82, 84. Corrigido 1 texto: Q81 alternativa A (usava o par
    Cu⁺/Cu para uma reação que oxida Cu⁺ a Cu²⁺; conclusão mantida). Varredura sem recados internos.
  - Falta: revisar a 2ª aplicação D1 (CD9) quando o 2º subagente terminar.

- 19/12/2026: **2015 2ª aplicação D1 (CD9): 90 fichas prontas** (1 subagente, autorizado pela Roberta;
  `r2015rea_D1_comum.py` e lotes `r2015rea_D1_lote01` a `lote09`). `comentarios.py`: 0 erro.
  - Sem habilidade do INEP nas 90 (ver.py: "INEP None"): sem regra 10 nem "Dados do INEP". Sem nível de dificuldade.
  - Links: Descomplica nas 90 (".../2015-segunda-aplicacao/primeiro-dia/"); Assaad em quase todas (chama de
    "ENEM PPL 2015, caderno branco (09)"); Agatha em várias. Sem letra visível: Q7, 9, 10, 11, 18, 20, 21, 23, 27, 35, 37, 40.
  - Divergências registradas no extra= (ficha segue o gabarito): Q31 (Assaad marca B e conclui C), Q55 (uma
    resolução chega a 50 W supondo corrente nominal; o certo é 25 W).
  - Minha revisão: refeitas em Python as contas das Q46, 49, 50, 51, 55, 63, 67, 74, 77, 80, 82, 85, 86, 89 e
    conferidas as figuras de Q46, 49, 50, 74, 80, 89. Corrigido 1 texto: Q77 alternativa D (citava um segundo
    caminho, "não converter kPa", que dá 0,0018 m e não 18 m). Varredura sem recados internos.
  - Para revisar (escolha do subagente): Q24 classificada como Geografia/"Vida urbana" com Era Vargas em segundo.
  - **2015 completo nas fichas** (D1 e D2, regular e 2ª aplicação), todas `revisado: false`. Próxima frente:
    os 13 comentários de redação (2007-2014), conforme a Roberta decidir.
- 19/12/2026 (correção): proposta de redação de **2004 (regular) revisada e liberada para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança. Numeração 1-5 e a descrição do quadrinho (texto 1) são nossas.
- 19/12/2026 (correção): propostas de redação de **2005 e 2003 (regular) revisadas e liberadas para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança. Numeração dos textos e descrições das imagens são nossas.
- 19/12/2026 · aviso da back: a matriz de habilidades agora fica em `data/matrizes/enem2009.json` (antes
  `data/enem/matriz_referencia.json`); `docs/comentarios_enem.md` (linha 44) cita o caminho antigo. No banco,
  a habilidade de cada questão ganhou o campo `matriz` ("enem2009"); `regra10.py` e `comentarios.py` não mudam.

- 19/12/2026: **Comentários de redação 2007-2014 escritos (13)**: 2007, 2008, 2009 (regular) e 2010-2014 (regular e
  reaplicação), em `data/redacao/comentarios/<id>.json`, todos `revisado: false`. Script: `scripts/fichas_enem/redacao_2007_2014.py`
  (rodar e depois `python3 scripts/redacao/empacotar.py`). `redacao.js`: 37 comentários (eram 24); propostas inalteradas.
  - Repertórios só com leis e documentos vistos em busca (Planalto, TSE para a Constituição, MPF, Conanda via MPBA,
    CDC art. 37 via LegJur). 2008: o comentário avisa que o tema é resumo nosso e que a prova pede escolher 1 de 3 ações.
  - Faltam: 2003, 2004 e 2005 (liberadas pela correção em 19/12, ver abaixo) e 2006 (ainda em revisão). Nada publicado.
- 19/12/2026 (correção): proposta de redação de **2002 (regular) revisada e liberada para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança. Numeração 1-5 e a descrição da foto são nossas.

- 19/12/2026: **Pausa (sessão longa). Retomar aqui numa sessão nova:** comentários de redação de 2002, 2003, 2004, 2005 e 2006
  (todos liberados pela correção; ver `correcao.md`). Copiar o padrão de `scripts/fichas_enem/redacao_2007_2014.py` num script novo
  (ex.: `redacao_2002_2006.py`), repertórios só com URL vista em busca, depois `python3 scripts/redacao/empacotar.py`,
  `python3 scripts/comentarios.py` e commit.  Nada em andamento; tudo no GitHub.

- 19/12/2026: **Comentários de redação 2002-2006 escritos (5, todos regulares)** em `data/redacao/comentarios/<id>.json`,
  todos `revisado: false`. Script: `scripts/fichas_enem/redacao_2001_2006.py` (era `redacao_2002_2006.py`) (rodar e depois `python3 scripts/redacao/empacotar.py`).
  `redacao.js`: 42 comentários (eram 37); propostas inalteradas. `comentarios.py`: 0 erro.
  - Repertórios só com URL vista em busca: Constituição (TSE), Ficha Limpa, Estatuto do Desarmamento (compilado), Marco Civil,
    ECA, Política Nacional do Livro (Lei 10.753) e Política Nacional de Leitura e Escrita (Lei 13.696), todos no Planalto.
  - Cada comentário avisa ao professor que os critérios de correção mudaram desde a prova; os repertórios posteriores à prova
    estão sinalizados no "Para o professor".
  - Sobra: 1999, 2000 e 2001 têm proposta sem comentário. 2001 feita depois (entrada abaixo). `data/redacao/pacotes/` aparece
    como não rastreado no git (a doc diz "fora do git"; falta no .gitignore; já registrado em `problemas-front-back.md`, Back, 18/12). Não commitado. Nada publicado.
- 19/12/2026 (correção): proposta de redação de **2001 (regular) revisada e liberada para comentar** (ver `docs/status/correcao.md`). Falas da tirinha conferidas. Lembrete: 2006 também já está liberada (desde 18/12).
- 19/12/2026 (correção): proposta de redação de **2000 (regular) revisada e liberada para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança.
- 19/12/2026: **Pausa (sessão longa). Retomar aqui numa sessão nova:** comentários de redação de 2003, 2004 e 2005
  (liberados pela correção em 19/12). Copiar o padrão de `scripts/fichas_enem/redacao_2007_2014.py` num script novo
  (ex.: `redacao_2003_2005.py`), repertórios só com URL vista em busca, depois `python3 scripts/redacao/empacotar.py`,
  `python3 scripts/comentarios.py` e commit. 2006 só depois que a correção liberar. Nada em andamento; tudo no GitHub.

- 19/12/2026 · **pedido da revisão (comentários de redação 2007-2014):** revisados, sem erro de conteúdo. Um ajuste
  sugerido, a fazer no seu script `scripts/fichas_enem/redacao_2007_2014.py` (a revisão não editou o JSON para a
  correção não sumir quando o script rodar de novo): `palavras_chave` deve trazer só termos do tema (`docs/redacao.md`:
  "os termos que não podem sumir do texto"; os 24 de 2015-2026 seguem isso). Tirar os interpretativos:
  2009 "responsabilidade"; 2010 reaplicação "solidariedade", "vítimas", "catástrofes"; 2011 reaplicação "inclusão";
  2013 reaplicação "inclusão", "trabalho"; 2014 reaplicação "juventude". Manter 2008 (tema é resumo nosso; termos vêm
  da proposta) e 2014 regular "criança" (= "infantil"). Conferir com `python3 scripts/fichas_enem/auditar_redacao.py`.
- 19/12/2026: **Comentário de redação 2001 (regular) escrito**, `revisado: false`, no mesmo script (renomeado para
  `scripts/fichas_enem/redacao_2001_2006.py`). Repertórios: Constituição (TSE) e Lei 6.938/1981, Política Nacional do Meio
  Ambiente (Planalto, URL vista em busca). `redacao.js`: 43 comentários. `comentarios.py`: 0 erro. Nada publicado.
  - Faltam comentários de 1999, 2000 e de outras propostas antigas que a correção ainda for liberando.

- 19/12/2026 · **pedido da revisão (comentários de redação 2002-2006):** revisados; sem erro de fato. Dois ajustes,
  no seu script de geração (não editei o JSON):
  - 2003 `entender_o_tema`: "A expressão “regras desse jogo” vem do texto 3" é impreciso: o texto 3 (Jurandir
    Freire Costa) fala em "jogo da violência" e "parar um jogo"; "regras" só aparece no tema. Sugestão: "A imagem
    do “jogo” vem do texto 3 (Jurandir Freire Costa): ...".
  - 2005 `palavras_chave`: tirar "direitos" (interpretativo, como os 7 de 2007-2014 acima). Manter "criança".

- 19/12/2026: **Comentário de redação 2000 (regular) escrito**, `revisado: false`. Script renomeado para
  `scripts/fichas_enem/redacao_2000_2006.py` (era `redacao_2001_2006.py`; gera 2000-2006). Repertórios: ECA art. 131 (Conselho
  Tutelar) e LDB art. 4º, I (Planalto, URLs vistas em busca). `redacao.js`: 44 comentários. `comentarios.py`: 0 erro. Nada
  publicado. Faltam só 1998 e 1999 (aguardando a correção).
- 19/12/2026 (correção): propostas de redação de **1999 e 1998 (regular) revisadas e liberadas para comentar** (ver `docs/status/correcao.md`). Nenhuma mudança. Com isso, todas as propostas de 1998 a 2026 estão liberadas.
- 19/12/2026: **Feitos os 2 ajustes pedidos pela revisão (redação 2002-2006)** em `scripts/fichas_enem/redacao_2000_2006.py`:
  2003 "A imagem do “jogo” vem do texto 3 (Jurandir Freire Costa)"; 2005 sem "direitos" nas palavras-chave. Regenerado,
  `empacotar.py` e `comentarios.py` (0 erro). Nada publicado. Segue pendente o ajuste de palavras-chave de 2007-2014.
- 19/12/2026: **Feito o ajuste de palavras-chave de 2007-2014** pedido pela revisão, em `scripts/fichas_enem/redacao_2007_2014.py`:
  tirados 2009 "responsabilidade"; 2010 rea "solidariedade", "vítimas", "catástrofes"; 2011 rea "inclusão"; 2013 rea "inclusão",
  "trabalho"; 2014 rea "juventude". `auditar_redacao.py`: esses 5 agora "ok" (relatório da revisão não commitado aqui, é da área
  revisão). `comentarios.py`: 0 erro. Nada publicado. Aviso: o auditor aponta "criança e adolescente" em 2000 e "direitos" em 2001
  (fora do pedido; a revisão decide).

- 19/12/2026: **Comentários de redação 1998 e 1999 (regular) escritos**, `revisado: false`. Script renomeado para
  `scripts/fichas_enem/redacao_1998_2006.py` (era `redacao_2000_2006.py`; gera 1998-2006). Repertórios: 1998 Constituição
  art. 205 (TSE) e LDB art. 37 (Planalto); 1999 Constituição art. 1º, parágrafo único, e Estatuto da Juventude (Planalto);
  URLs já vistas em busca. Palavras-chave só do tema. Também corrigido 2000: "criança e adolescente" virou "criança" e
  "adolescente". `auditar_redacao.py`: 1998, 1999 e 2000 "ok" (relatório não commitado; é da revisão). `redacao.js`:
  46 comentários (todas as propostas, 1998-2026). `comentarios.py`: 0 erro. Nada publicado.

- 19/12/2026: **Redação — resumo para retomar** (substitui os avisos de pausa anteriores sobre redação):
  - Situação: **todas as 46 propostas de redação (1998-2026) têm comentário**, todos `revisado: false`. Scripts:
    `scripts/fichas_enem/redacao_1998_2006.py` (1998-2006) e `redacao_2007_2014.py` (2007-2014). Nada publicado.
  - Próximo passo: esperar a revisão dos comentários de 1998, 1999 e 2000 (pedido anotado em `docs/status/revisao.md`)
    e fazer os ajustes que ela pedir no script. O auditor ainda aponta "direitos" (2001) e "criança" (2005): a revisão decide.
  - Atenção: `data/redacao/pacotes/` (gerado pelo empacotador) não vai para o git; se aparecer como não rastreado, rode
    `echo "data/redacao/pacotes/" >> .git/info/exclude` (o `.gitignore` está pendente com a back).
  - Fichas de questões: seguir o "Retomar aqui" de 2014 regular D1 (entrada de 20/12 abaixo), da sessão ativa da área.

- 19/12/2026 · **Sessão ativa da área fichas: session_01JkFeWmuNNCj17UXJNvndd8** (decisão da Roberta). Outras sessões de fichas:
  não comecem trabalho novo da área sem ela pedir. Motivo: duas sessões fizeram o mesmo trabalho duas vezes hoje (2002-2006 e 1999).
  - Provas liberadas sem fichas: 2011-2014 (18 provas: 2011-2013 regular e reaplicação; 2014 regular, reaplicação e 3ª aplicação).
- 20/12/2026: **2014 regular D1 (CD1): fichas Q1-10 escritas** (sem subagentes). Scripts: `scripts/fichas_enem/r2014reg_D1_comum.py`
  (cópia do comum de 2015, prefixos `d14d1`/`a14d1`/`g14d1`) e `r2014reg_D1_lote01_Q001_010.py`. `comentarios.py`: 0 erro. Sem nível
  de dificuldade (decisão de 14/12). Regra 10 nos 10 (habilidades H3-H29 vindas do banco).
  - Links: Descomplica nas 10 (letra visível); Assaad em 9 (Q2 não apareceu). Q4: o Projeto Agatha marca E porque usa outra ordem
    de alternativas ("conhecimento inabalável" = D no azul); não usado. Nenhuma divergência de gabarito.
- 20/12/2026: sessão session_01JkFeWmsaU8UkMH6vDV4rc5 (redação 1998-2006) **encerrada**; nada em andamento, tudo no GitHub. Os
  comentários de redação estão completos (1998-2026); só voltar a eles quando a revisão pedir ajustes (ver "Redação — resumo
  para retomar" acima).
- 20/12/2026: **2014 regular D1: fichas Q11-20 escritas** (`r2014reg_D1_lote02_Q011_020.py`). `comentarios.py`: 0 erro.
  - Links: Descomplica nas 10; Assaad em 9 (Q11: o `?p=` que apareceu não bate com a sequência, não usado); Agatha em Q11, 15, 18, 19.
    Nenhuma divergência de gabarito. Q16: alternativas são fotos (conferidas à vista; C = mãos modelando panela de barro).
  - **Retomar aqui:** lote 3 (Q21-30) com `python3 scripts/fichas_enem/ver.py 2014-regular-D1-CD1 21 30`; buscar início do enunciado
    + "ENEM 2014" (Descomplica quase sempre; Assaad `?p=` em blocos que descem 1 por questão: Q3-10 = 26849-26842, Q12-15 =
    27373-27370, Q16-20 = 27382-27378; confirmar pelo resumo da busca).
- 20/12/2026 (correção) · **pedido da Roberta:** 2011 2ª aplicação D2 Q163 teve o gabarito trocado de B (oficial) para **D** (1/4: mesma altura e raio dobrado → volume 4 vezes maior; razão C₁/C₂ = 1/4). No comentário dessa questão, explicar ao aluno que o gabarito oficial do INEP era B, que a conta dá D e que o INEP descartou o item da nota. Ainda não há ficha dessa prova; vale quando ela for comentada.
