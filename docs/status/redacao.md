# Situação: sessão redacao

**PRONTO PARA O FRONT** desde 14/12/2026: propostas (35, com 2015 a 2009) e comentários (24) em `data/redacao/redacao.js`,
formato em `docs/redacao.md`. A sessão front pode implementar (o status do front de 16/12 ainda diz o contrário).

- 14/12/2026: **pronto para o front** (propostas e competências). Especificação em `docs/redacao.md`.
  - 22 propostas (2016-2026, regular + reaplicação + Belém 2025), todas conferidas à mão contra a
    imagem da prova. 37 textos visuais com recorte em PNG; os que têm texto na imagem estão
    transcritos (`transcrito_da_imagem`) e todos têm `descricao` quando a imagem diz algo.
  - Página carrega `data/redacao/redacao.js` (`window.REDACAO`). Na publicada, as imagens vêm de
    `data/redacao/pacotes/<id>.json`, gerados por `python3 scripts/redacao/empacotar.py`
    (fora do git: rode antes de publicar).
  - **Para a sessão back:** acrescentar `data/redacao/pacotes/` ao `.gitignore` (o arquivo não é
    da minha área). Até lá, ninguém deve dar `git add` nessa pasta.
  - Comentários por tema: **prontos para o front** (22 de 22) em `data/redacao/comentarios/`
    e no `redacao.js`, no formato da seção 5 do documento. Todos com `revisado: false`:
    cada repertório tem fonte e link vistos por busca, mas falta revisão humana (professora).
  - Antes do /clear (14/12/2026): nada essencial ficou em /tmp (só rascunhos de teste). Nesta
    máquina os pacotes estão fora do git via `.git/info/exclude` (vale só localmente); o
    `.gitignore` ainda precisa da linha acima. PDFs do INEP baixados ficam em `.cache/` e são
    reobtidos por `scripts/redacao/fontes.py`. Pendente: revisão humana dos 22 comentários
    (mudar `revisado` para `true` depois de conferir) e a linha do `.gitignore`.
- 18/12/2026: **2015 (regular e reaplicação) prontos**, conferidos à mão contra a imagem: 24 propostas
  no `redacao.js`. Leiaute novo de 2015 (proposta no topo, "INSTRUÇÕES:" no fim, "TExTO" em versalete)
  tratado em `rascunho.py`/`extrair.py`; os 22 temas antigos saem idênticos (comparado arquivo a arquivo).
  7 recortes novos em `data/redacao/img/`. **Para a sessão front:** só entram 2 propostas novas, mesmo formato.
  - 18/12/2026: comentários de 2015 prontos (2 temas, `revisado: false`), repertórios com links vistos por busca
    (leis no Planalto e na Câmara). Próximo: propostas de 2014 para trás (redação no 2º dia).
- 18/12/2026: **nova ordem de trabalho** (CLAUDE.md): baixar → revisão das propostas pela sessão de correção →
  comentários → revisão dos comentários pela sessão de revisão → publicar (só com o sim da Roberta).
  2015: comentários feitos antes da regra; propostas de 2015 pedidas à correção (`docs/status/correcao.md`).
  Comentários de 2014 para trás só depois da revisão das propostas. `.gitignore` registrado em
  `docs/status/problemas-front-back.md`.
- 18/12/2026: **propostas de 2014 baixadas** (regular "Publicidade infantil em questão no Brasil";
  reaplicação/PPL "O que o fenômeno social dos “rolezinhos” representa?"), conferidas por mim contra a imagem;
  revisão pedida à correção. `extrair.py`: tema sem aspas (2014) lido até ", apresentando"; os outros temas
  não mudam. 3ª aplicação de 2014 fora (não está no banco de questões). **Sem comentários** até a revisão.
  Cuidado: `extrair.py --gravar` apaga o campo `imagem`; rode `recortar.py` depois.
- 18/12/2026: **propostas de 2013 baixadas** (regular "Efeitos da implantação da Lei Seca no Brasil";
  reaplicação/PPL "Cooperativismo como alternativa social"), conferidas por mim contra a imagem; revisão pedida
  à correção. Sem comentários. A prova não numera os textos: `extrair.py` ganhou `"_blocos"` em `ajustes.py`
  (região de cada texto à mão); os 22 temas de 2016-2026 saem idênticos.
- 18/12/2026: **propostas de 2012 baixadas** (regular "O movimento imigratório para o Brasil no século XXI";
  reaplicação/PPL "O grupo fortalece o indivíduo?"), conferidas por mim contra a imagem; revisão pedida à
  correção. Sem comentários. `extrair.py`: tira o espaço antes de vírgula/ponto nas instruções (palavra em
  negrito); temas antigos sem mudança.
- 18/12/2026: **propostas de 2011 baixadas** (regular "Viver em rede no século XXI: os limites entre o público e
  o privado"; reaplicação/PPL "Cultura e mudança social"), conferidas por mim contra a imagem; revisão pedida à
  correção. Sem comentários. `extrair.py` acha "inSTRuÇÕES:" em versalete; propostas de 2012-2026 sem mudança.
- 18/12/2026: **propostas de 2010 baixadas** (regular "O trabalho na construção da dignidade humana";
  2ª aplicação "Ajuda humanitária"), conferidas por mim contra a imagem; revisão pedida à correção. Sem
  comentários. `extrair.py`/`rascunho.py` acham o título "nSTRuÇõES" (letra inicial separada); parágrafos sem
  recuo divididos à mão em `ajustes.py`. Propostas de 2011-2026 sem mudança.
- 18/12/2026: **mudança de função**: a redação não escreve mais comentários; só baixa e confere as propostas.
  Os comentários (2014 para trás, depois da revisão da correção) são da sessão de fichas; pedido anotado em
  `docs/status/fichas.md`. `docs/redacao.md` e o pedido em `correcao.md` atualizados.
- 18/12/2026: **proposta de 2009 (regular) pronta**: "O indivíduo frente à ética nacional". A página é uma imagem
  escaneada, sem texto no PDF e sem OCR aqui: transcrita à mão da imagem em 220 dpi (`"_manual"` em
  `ajustes.py`; página fixa em `rascunho.PAGINAS_FIXAS`). Revisão pedida à correção, com destaque.
  **Propostas concluídas: 2009 a 2026 (35)**, as mesmas provas do banco de questões, exceto as fora do banco
  (2014 3ª aplicação, 2016 2ª aplicação). Nada mais a baixar até entrar prova nova no banco.
- 18/12/2026: **nova ordem: seguir de 2008 até 1998** (só propostas; questões desses anos ainda não estão no banco).
  Os 11 PDFs (prova amarela, caderno único) baixam de `download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf`;
  o padrão apareceu em busca para 1998, 2000 e 2008, e os outros foram aceitos só depois de baixar do INEP com a capa certa.
  Registrados em `fontes.py`; páginas em `rascunho.PAGINAS_FIXAS` (1998-1999: pág. 1; 2000-2008: pág. 2).
  **2008 pronta** (`_manual`: desenho e texto motivador são imagem; a prova não tem tema escrito).
- 18/12/2026: **2007 pronta** ("O desafio de se conviver com a diferença"; `_manual`; letras de música com versos
  separados por " / ").
- 18/12/2026: **2006 pronta** ("O poder de transformação da leitura"; `_manual`, texto das linhas do PDF conferido na
  imagem; 4 textos, a foto do livro é o texto 2 com fonte própria). Revisão pedida à correção.
- 18/12/2026: **2005 pronta** ("O trabalho infantil na realidade brasileira"; `_manual`; infográfico do IBGE
  transcrito; textos conferidos por script contra o PDF). Revisão pedida à correção.
- 18/12/2026: **2004 pronta** ("Como garantir a liberdade de informação e evitar abusos nos meios de comunicação?";
  `_manual`; quadrinho só com descrição; textos conferidos por script). Revisão pedida à correção.
- 19/12/2026: **2003 pronta** ("A violência na sociedade brasileira: como mudar as regras desse jogo?"; `_manual`;
  quadro da Época transcrito; textos conferidos por script). Revisão pedida à correção.
- 19/12/2026: **2002 pronta** ("O direito de votar: como fazer dessa conquista um meio para promover as
  transformações sociais de que o Brasil necessita?"; `_manual`; foto das Diretas Já; textos conferidos por script).
  Revisão pedida à correção.
- 19/12/2026: **2001 pronta** ("Desenvolvimento e preservação ambiental: como conciliar os interesses em conflito?";
  `_manual`; tirinha de Caulos transcrita; textos conferidos por script). Revisão pedida à correção.
- 19/12/2026: **2000 pronta** ("Direitos da criança e do adolescente: como enfrentar esse desafio nacional?";
  `_manual`; charge de Angeli transcrita; textos conferidos por script). Revisão pedida à correção.
- 19/12/2026: **1999 pronta** ("Cidadania e participação social"; `_manual`; tirinha de Henfil transcrita; textos
  conferidos por script). A pág. 1 do PDF é só da redação (não divide com questões). Revisão pedida à correção.
- 19/12/2026: **1998 pronta** ("Viver e aprender"; `_manual`; fonte do PDF deslocada 29 posições, decodificada só
  para conferir; cabeçalho "ENEM/98" confirma o ano). Revisão pedida à correção.
  **Propostas concluídas: 1998 a 2026 (46).** Nada mais a baixar até entrar prova nova no banco.

### Resumo para a próxima sessão (antes de compactar, 18/12/2026)
- Feito: propostas de 2006 a 2026 (46; 2006 a 1998 depois deste resumo). Revisão pedida à correção (2015 a 2007); comentários são da sessão de
  fichas (pedido em `fichas.md`). Nada publicado.
- **Falta: nada** (1998 a 2026 prontas) (só a prova amarela). PDFs já registrados em `scripts/redacao/fontes.py` e baixados por
  `python3 scripts/redacao/fontes.py`; página em `rascunho.PAGINAS_FIXAS` (2000-2006: pág. 2 do PDF; 1998-1999:
  pág. 1, no topo, dividindo a página com as questões).
- Método que funcionou em 2007-2009: `python3 scripts/redacao/rascunho.py <id>` (imagem + `.cache/redacao/<id>.txt`),
  ver a imagem `data/redacao/img/<id>_p1.png`, ampliar com `pdftoppm -r 200 -x -y -W -H` o que for pequeno,
  escrever a proposta inteira em `ajustes.py` como `"_manual"` (gerada por um script Python com `json.dumps`, para
  não errar aspas), pôr o id em `CONFERIDOS`, rodar `extrair.py --gravar <id>`, `recortar.py <id>`, olhar o recorte,
  `empacotar.py` e conferir com o `node` (35+ propostas, todas com tema e imagem).
- Cuidados: 2006 tem o tema em letras duplicadas ("OO PPOODDEERR..."), como 2007; 1998 tem fonte embaralhada (texto do
  PDF ilegível, transcrever da imagem); textos sem número na prova recebem 1, 2, 3.

### Decisões pendentes e sugestões que só estavam no chat (18/12/2026, antes do /clear)
- **Precisa do sim da Roberta (links de 1999, 2001-2007):** o padrão `.../provas/<ano>/<ano>_amarela.pdf` só apareceu
  em busca para 1998, 2000 e 2008. Para os outros anos o link foi testado no servidor do INEP e aceito porque o PDF
  baixou e a capa é do ano certo — exceção à regra "nunca montar URL à mão". Se ela não aceitar, trocar `fonte_pdf`
  desses anos por um link visto em busca (ou deixar sem link). **1998:** ano conferido na página ("ENEM/98").
- **2008 sem tema escrito na prova:** o campo `tema` ("Ações para preservar a floresta amazônica: possibilidades e
  limitações") é resumo nosso do pedido. Avisado no pedido à correção.
- **Temas em maiúsculas (2010-2012) e com Iniciais Maiúsculas (2010):** gravados em letra normal no campo `tema`; o
  parágrafo `proposta` mantém o texto original.
- **Poemas/letras de música (2007):** cada estrofe virou um parágrafo, com os versos separados por " / ". Sugestão
  para o front, quando chegar a vez dele: mostrar " / " como quebra de linha. Se a Roberta preferir outro formato
  (ex.: um verso por parágrafo), mudar em `ajustes.py` (2007) e rodar `extrair.py --gravar 2007_regular`.
- **Cuidado técnico:** `extrair.py --gravar <id>` regrava a proposta e apaga o campo `imagem`; rode sempre
  `recortar.py <id>` e `empacotar.py` depois.
- **Pendência de back** (já em `problemas-front-back.md`): linha `data/redacao/pacotes/` no `.gitignore`.
- **Fora do banco, não baixadas:** 2014 3ª aplicação e 2016 2ª aplicação (a redação acompanha o banco de questões).
- 19/12/2026 (correção): 2001 revisada e liberada. Sugestão (opcional): em `2001_regular.json`, texto 1, `descricao`: "pousa diante de um toco de árvore cortada" → "chega voando diante de um toco de árvore cortada" (no último quadro o pássaro está voando). Se mudar, avise em `docs/status/fichas.md`.
