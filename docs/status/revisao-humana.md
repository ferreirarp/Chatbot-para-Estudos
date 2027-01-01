# Situação: revisão humana (página da Roberta, antes de publicar)

## LEIA PRIMEIRO: mudança de método pedida pela Roberta (26/12/2026)
O que ela pediu, em resumo do chat:
- Viu títulos, subtítulos e referências sem formatação adequada; quer um script que ache e conserte **sem ação humana**.
- Quer revisar **por amostra**: vê uma certa quantidade de questões, diz os **problemas gerais**, eles são consertados por script, e o ciclo
  se repete até sobrarem poucas questões para olhar a fundo. Não quer mais aprovar uma a uma como regra.
- A interface de correção deve ser adaptada a isso e funcionar **sem baixar arquivo**, porque as questões mudam continuamente.
- Uma sessão muda a interface; outra cria uma página inicial do projeto com links para as interfaces.

Três sessões novas (sucedem a sessão "Revisão humana ENEM"), no mesmo branch, cada uma só nos seus arquivos:
| Sessão | Faz | Edita | Status |
|---|---|---|---|
| Formatação | script de títulos, subtítulos e referências; depois, os problemas gerais que ela apontar | script novo em `scripts/`, chamada em `gerar_banco.py`, `juntar_linhas.py` e sua lista, banco gerado, `docs/revisao-humana/` | este arquivo |
| Interface | revisão online por amostra | `scripts/revisao_humana.py` e arquivos novos da interface | `docs/status/interface-revisao.md` |
| Página inicial | página com links | `inicio.html` (novo; `index.html` é o chatbot antigo, não mexer) | `docs/status/pagina-inicial.md` |

Precisou de arquivo de outra: escrever o pedido no status dela. **A página do Banco de Questões continua sem publicação** até o sim dela.

**Medido em 26/12** no banco (6.470 questões do ENEM): 740 começam com parágrafo curto sem ponto final (título provável; a conta inclui rótulos
como "Texto I"), nenhum em negrito; ~4.280 parágrafos com cara de referência, só 5 com negrito. Só 5 blocos têm `estilo` titulo/legenda/fonte. No PDF
a obra sai em negrito e o título em negrito e centralizado (ex.: 2013 reg. D1 Q006, Q019, Q039).
**Pendências de texto que entram nesse trabalho:** 2013 reg. D2 Q099 (dois versos juntados), D2 Q123 (título e subtítulo juntados), D1 Q019 (dois
versos partidos), D1 Q013 (referência partida e comando colado); detalhes em `problemas-front-back.md`, seção Back.
**Situação da prova-piloto:** 2013 reg. D1 com 7 de 7 obrigatórias aprovadas (correção dela na Q039: não desfazer). 2013 reg. D2: página enviada
e baixada por ela (a de 16 MB não baixou; a de 7 MB, com imagens em WebP, sim); nenhuma decisão recebida.

**Formatação automática: feita em 26/12** (resultado, medidas e como desfazer na seção "Formatação automática", no fim deste arquivo).

**A interface online está no ar: seguir `docs/status/interface-revisao.md`.** As seções abaixo descrevem o método anterior (arquivo baixado,
`decisoes_*.json`, comando `guardar`), que saiu do script; ficam só como histórico.

Script: `scripts/revisao_humana.py`. A página aprova, corrige textos e comentários, marca borda errada e exclui questões
de autoria. **Autorização da Roberta (22/12/2026):** gravar no banco e nas fichas só o que ela corrigir ou excluir na
página. Nada é publicado: continua valendo o sim dela (CLAUDE.md).

## Como usar (qualquer sessão)
1. `git pull` e `python3 scripts/revisao_humana.py gerar <prova>` (ex.: `2013_regular_D1_CD1`; questões de autoria:
   `proprio_biologia-banco-200`). Cria `.cache/revisao-humana/revisao_<prova>.html` (fora do git, ~12 MB). Enviar no chat.
2. Ela abre no navegador, revisa, clica em "Baixar decisões" e anexa `decisoes_<prova>.json` no chat.
3. **Antes de gravar:** `git pull` e ver em `docs/status/` se fichas ou correção estão mexendo na mesma prova. Se
   estiverem, esperar.
4. `python3 scripts/revisao_humana.py guardar <arquivo>`: registra em `docs/revisao-humana/<ano>.json` (autorais:
   `proprio.json`), grava as correções e gera o banco e os `.js` das fichas de novo.
5. Ler a saída: **CONFLITO** = o texto mudou no repositório depois que a página foi gerada; não foi gravado, mostrar a ela.
   **RECORTAR DE NOVO** = borda errada: refazer a figura a partir do PDF (`docs/regras/correcao.md`) e trocar `situacao`
   para `"refeita"` em `docs/revisao-humana/<ano>.json`.
6. Verificador, commit pelo nome dos arquivos e push. Desfazer: `git revert` do commit.

`aplicar <prova>` grava de novo as correções já registradas (rodar depois de um lote antigo de fichas, que as desfaz).

## Onde cada correção é gravada
- Texto da questão ou texto-base do ENEM: `data/enem/edicoes/edicoes.json`, somando ao que a correção já editou.
- Questão de autoria (corrigir ou excluir): `data/proprias/<colecao>.json`; a exclusão tira também a ficha.
- Comentário: `data/enem/comentarios/<prova>.json`.

## Como ler as decisões
Prova → id → `decisao` ("aprovado", "problema" ou null), `nota`, `motivos` (avisos do auditor/verificador),
`correcoes` (campo → `antes`/`depois`), `bordas` (imagem → `nota`, `situacao`), `excluir`, `data`.
Questão ausente = nada decidido.

## O que entra na página
Prova inteira: 1. apontadas pelo auditor da habilidade e pelo verificador, com o motivo; 2. 5 sorteadas (sorteio fixo por
prova; só muda se mudar a lista de apontadas ou uma sorteada for excluída); 3. o resto, opcional.

## Situação (22/12/2026)
- Página testada no Chromium com `2013_regular_D1_CD1` (as 90 questões abrem, com imagens e página do PDF) e
  `proprio_biologia-banco-200`. Gravação testada numa cópia descartável do repositório: enunciado, bloco, alternativa,
  texto-base (também 2009 reg D2 Q96), ficha, exclusão, repetição, conflito e arquivo inválido. Nenhuma decisão real ainda.
- Não testado: página de prova com inglês/espanhol e de 1998-2008 (o cabeçalho "QUESTÃO N" pode ser outro; o script avisa
  quando não acha a página do PDF); refazer um recorte a partir da nota dela.
- Não editável na página: gabarito, habilidade, links e recursos, ordem dos blocos (usar a nota).
- Questões criadas direto na página publicada não estão no repositório; lá já existe "Excluir questão".
- O verificador não cobre 1998 e 1999 (`manutencao.py` só lê pastas `20*`). O auditor só cobre fichas com habilidade.
- Verificador: 585 pendências antes e depois (nada do banco mudou).

## Pedidos da back (22/12/2026)
- O texto das questões mudou no banco em 22 e 23/12 (linhas do PDF juntadas, `scripts/juntar_linhas.py`). **Página gerada antes disso:
  gerar de novo**, senão as correções de texto saem como CONFLITO.
- `corrigir_enem()`, questão sem blocos: gravar `{"enunciado": ..., "corrido": True}` em vez de só `enunciado`, para a regra
  não mexer no texto que a Roberta corrigiu (risco pequeno: hoje atingiria 14 das 2.864 questões sem blocos).
- `paragrafos()` copiada de `questoes.html`: **feito pela back em 23/12** (a pedido da Roberta), igual nas duas páginas.

## 23/12/2026: página da 2013 regular D1 gerada de novo
- `revisao_2013_regular_D1_CD1.html` enviada à Roberta no chat: 90 questões (7 obrigatórias), todas abrem com a página do PDF e as
  figuras. Nada publicado. Verificador: mesma lista de antes.
- **Decisões recebidas (7 de 7 obrigatórias, 26/12):** em `docs/revisao-humana/2013.json`. Aprovadas: Q009, Q089, Q046, Q068,
  Q065, Q053 e Q039. Na Q039, ela corrigiu o texto e depois pediu no chat para devolver o fim da referência e aprovar; gravado
  em `edicoes.json`, banco gerado de novo. As 83 opcionais não têm decisão. Verificador: 585 antes e depois. Nada publicado.
- **Cuidado:** o navegador dela ainda guarda a Q039 antiga ("problema", sem o fim da referência). Se vier outro arquivo desta prova,
  tirar a Q039 dele antes de `guardar`, salvo se a `data` dela for posterior à de `docs/revisao-humana/2013.json`.
- O banco gerado em 26/12 também recebeu as fichas de 2012 regular D1 Q1-80, que já estavam no branch.
- "Os netos de teus mulatos" é a **D2 Q099**, não está no D1. Dois versos colados nela e dois partidos na D1 Q019: pedido à back em
  `problemas-front-back.md` (23/12). Depois do conserto, gerar de novo a página da prova que mudou.
- Copiar a prévia para o Word (cópia real no Chromium, colada no LibreOffice; Word não testado): cada verso vira quebra de linha
  (Shift+Enter) dentro de um só parágrafo; poema, referência e comando ficam em parágrafos separados.

## 26/12/2026: página da 2013 regular D2 enviada à Roberta
- `revisao_2013_regular_D2_CD7.html`: 95 questões (21 obrigatórias), testada no Chromium, inclusive inglês e espanhol: todas abrem com
  PDF, figuras e ficha. Nenhuma decisão recebida.
- Defeitos já com a back, não corrigir à mão: Q099 (versos colados) e Q123 (título e subtítulo colados). Depois do conserto, gerar de novo.
- **Q039 do D1, decisões opostas em 26/12:** o commit d7a2e5dc (17:01) registrou "deixar como ela enviou"; o 6559e357 (17:02) devolveu a
  referência e aprovou, a pedido dela no chat. **Confirmado por ela em 26/12: fica com a
  referência completa e aprovada.** Não perguntar de novo.

## 26/12/2026: Formatação automática de títulos, subtítulos e referências (sessão Formatação)
**Duas peças** (os PDFs não estão no git; o banco precisa ser gerado sem eles):
1. `scripts/formatacao_pdf.py [ano/prova ...]` lê o PDF e grava `data/enem/formatacao/<ano>_<prova>.json` (70 provas liberadas): o que é título,
   subtítulo, rótulo ("TEXTO I"), referência, legenda de obra e verso, com negrito, itálico e quebras. Só rodar de novo se a regra ou a prova mudar.
2. `scripts/formatar_textos.py`, chamado por `gerar_banco.py` depois de `juntar_linhas.py`, acha cada trecho no texto do banco e aplica os estilos que a
   página já entende (`centro`, `titulo`, `fonte`, `legenda`, `**`, `__`). As letras são sempre as do banco; **se alguma mudar, para com erro**.

**Resultado:** 5.759 trechos formatados; 4.191 questões mudaram, 2.253 delas eram texto simples e ganharam `blocos`. Conferido: mesmos ids, nenhuma
letra, figura ou outro campo mudou. Verificador idêntico antes e depois (586 pendências: a 586ª já existia antes deste trabalho).
A edição da Roberta na 2013 reg. D1 Q039 foi mantida: o texto é o dela, a referência só ganhou o estilo.

**Medidas** (páginas sorteadas de provas não usadas no ajuste, comparadas com a imagem do PDF; títulos, subtítulos, rótulos, referências e legendas):
| Amostra | Certos | Perdidos | Formatados por engano |
|---|---|---|---|
| 1ª: 21 páginas de 7 provas | 62 de 65 (95%) | 3 | 0 |
| 2ª: 15 páginas de 15 outras provas, depois de corrigir as causas da 1ª | 64 de 68 (94%) | 4 | 0 |

Perdidos da 2ª (não corrigidos): 2011 reapl. D2 Q126 (referência em letra maior), 2014 3ª apl. D2 Q170 (título da tabela e linha "Fonte:"), 2016 2ª apl. D2
Q133 (legenda fora do centro). Depois da 2ª medida só mudou a regra do verso comprido dobrado (2013 reg. D1 Q006; 2016 2ª apl. D2 Q114).
Limites: a contagem foi feita por uma sessão só, olhando as imagens; versos não entraram na conta.

**Em dúvida, não formatado:** `docs/status/listas/formatacao_duvidas.json` (atualizada na seção seguinte).

**Não resolvido:**
- Parágrafos, falas e versos emendados: resolvido em 26/12, ver a última seção.
- Referência fora do lugar no texto extraído: ver `problemas-front-back.md` (exige mudar a ordem do texto).

**Desfazer tudo:** tirar a chamada `formatar_no_banco(...)` de `gerar_banco.py` e gerar o banco. **Uma questão:** apagar a entrada dela no JSON de
`data/enem/formatacao/` (volta se `formatacao_pdf.py` rodar de novo nessa prova).

## 26/12/2026: Negrito e itálico no meio do texto e nas alternativas (sessão Formatação, pedido da Roberta)
Mesmas duas peças. `formatacao_pdf.py` grava em `enfases` cada trecho em negrito ou itálico com as 20 letras vizinhas de cada lado;
`formatar_textos.py` só marca (`**`, `__`) quando as vizinhas apontam **um único lugar** no texto do banco. Questão que já tinha marca ou estilo
posto à mão não recebe realce novo. Se algo além das marcas mudar, para com erro.

**Resultado:** 4.549 realces; 1.510 questões e 2 textos-base mudaram; 63 questões de texto simples ganharam `blocos`. Conferido: mesmos ids, nenhuma letra ou
figura mudou; verificador idêntico antes e depois; os títulos e referências já formatados ficaram iguais. 2012 reapl. D2 Q133 ("termos em negrito") resolvida.

**Medida:** 24 questões sorteadas (16 que mudaram, 8 de Linguagens que não mudaram), comparadas com a imagem do PDF: 1 realce perdido (o "X" de "X²" na 2019
reg. D2 Q163) e nenhum posto por engano. Amostra pequena, conferida por uma sessão só.

**Em dúvida:** `formatacao_duvidas.json` passou a ter 136 questões ou textos-base. Nos realces, quase tudo é letra solta de fórmula ou rótulo de figura.
Sublinhado não foi tratado.

## 26/12/2026: Parágrafos, falas de teatro, versos e estrofes (sessão Formatação, pedido da Roberta)
**Causa:** `juntar_linhas.py` só adivinha pela largura das linhas; quando a última linha de um parágrafo enchia a coluna, ele era colado no seguinte.
**Conserto:** `formatacao_pdf.py` grava em `quebras` onde a prova começa parágrafo, item, verso ou estrofe (recuo, espaço entre linhas, margem), com as 12
letras vizinhas de cada lado; `formatar_textos.py` (`aplicar_quebras`) troca só o espaço naquele ponto. Se alguma letra mudar, para com erro.
Questão que já tinha estilo ou marca posta à mão não é tocada; os pares de `listas/quebras_a_juntar.json` são respeitados.

**Resultado:** 1.286 quebras corrigidas em 827 questões (a maioria: parágrafo que estava colado no anterior). Conferido: mesmos ids, nenhuma letra
mudou, verificador idêntico antes e depois; nas 81 questões com edição à mão que mudaram, nenhuma quebra corrigida à mão foi desfeita; 2013 reg. D1 Q039 igual.
**Conferência visual** (página ao lado do PDF): 1ª amostra, 47 questões, mostrou erros da regra, corrigidos; 2ª, 24 questões (inclui as que erraram),
mostrou 3 com "[…]" colado, corrigido; 3ª, 24 questões, 23 delas sorteadas: nenhuma quebra errada nova. Feita por uma sessão só.

**Sobrou:** `docs/status/listas/quebras_duvidas.json` (casos vistos nas amostras; pode haver outros iguais no banco).

## 01/01/2027: Poemas e prosa poética como no PDF (problemas da Roberta, 2013 D2 Q104)
**O que mudou:** linha deslocada no verso ("rapariga se") e quebra de linha de prosa poética agora saem como na prova.
- `docs/status/listas/poemas_como_no_pdf.json`: lista conferida à mão, `{id: {de, ate, centro}}` (primeiras e últimas palavras do poema).
- `formatacao_pdf.py` (função `poema`) mede no PDF as linhas e o recuo de cada uma e grava na chave `poema`; `formatar_textos.py`
  (`aplicar_poema`) só troca espaços e quebras: se alguma letra mudar, para com erro. O recuo vai para o texto como espaços largos (U+2003)
  no começo da linha; `questoes.html` os mostra com a classe `b-recuo` (encolhe em tela estreita).
- **Consertadas, 11:** 2009 reg. D1 Q065; 2011 reapl. D2 Q110; 2011 reg. D1 Q012 e Q087; 2012 reg. D2 Q113; 2013 reg. D2 Q104; 2014 reapl. D1
  Q064; 2015 reg. D2 Q091-inglês; 2016 reapl. D2 Q105 e Q124; 2018 reg. D1 Q030. Procura feita nas 72 provas do banco; nenhuma outra questão mudou.
- **Poema novo:** pôr na lista e rodar `python3 scripts/formatacao_pdf.py <ano/prova>` e `gerar_banco.py`.
