# Situação: sessão download (ENEM 1)

## RESUMO PARA RETOMAR (21/12/2026)
**Estado:** nada rodando. Tudo commitado e enviado. Nada publicado.

**2016 2ª aplicação: extraída e importada, pronta para correção** (21/12). Arquivos: `data/enem/2016/segunda_D1_CD2.json`
(90 questões) e `segunda_D2_CD7.json` (95), imagens em `data/enem/2016/img/`, oficiais em
`data/enem/oficial/2016_segunda_D1_CD2.json` e `..._D2_CD7.json`. Não está em `provas_liberadas.txt` (a correção libera).
- Gabaritos: D1 89 + Q52 anulada (`anulada: true`, sem gabarito); D2 95/95. Nenhuma divergência com os microdados.
  A resposta falsa "2: A" do gabarito do 2º dia não entrou (o D2 só tem Q91-180).
- Microdados: 90/90 e 95/95 associadas (códigos CH 337/357, CN 332/352, LC 341/361, MT 346/366). Escala conferida em
  360 (D1 CH) e 340 (D2 LC/MT) candidatos, erro máx. 0,054. Descartada da nota pelo Inep: D2 Q111.
- **Falta nota equivalente de CN no D1 (45 questões com `nota_equivalente: null`)**: o importador refaz a escala por
  amostra a cada execução; nesta vez a de CN saiu imprecisa (38 de 1500 com erro > 1 ponto) e não foi usada. Ela
  também apagou a escala de CN e as notas de CN da regular 2016; **desfiz isso** (`git checkout` dos 3 arquivos
  `2016_escala_notas.json`, `2016_regular_D1_CD1.json`, `2016_regular_D2_CD7.json`). Pedido à back em
  `docs/status/problemas-front-back.md`.
- Alertas da extração: D1 Q6 (alternativas são 5 mapas, salvas como imagem; texto vazio é esperado); D2 Q176 "fórmula
  recortada como imagem".
- Suspeitas do `checar.py 2016` (só 2ª aplic.): D1 Q053 Q070 Q082 (rótulo); D2 Q096 Q136 Q137 Q156 Q158 Q172 Q175
  (rótulo), Q105 Q151 Q167 (figuras seguidas), Q105 Q151 Q161 Q171 (borda de figura).
- Outros anos: nenhum arquivo já importado mudou (conferido com `git status`).

**Próximo passo desta área:** nenhum obrigatório. Ver "O que falta de 1998 a 2015" abaixo.

**Back concluiu em 22/12 (conferido pela download em 22/12):** o `importar_microdados.py` agora reaproveita a escala
gravada e nunca apaga uma área. A 2016 2ª aplic. D1 tem as 45 notas equivalentes de CN (0 faltando). No commit do
conserto (4282b13), o único arquivo de 2016 alterado foi `2016_segunda_D1_CD2.json`; regular e escala de 2016 iguais.
Q52 do D1: "Anulado" no PDF, mas o Inep pontuou com A; decisão da Roberta: só avisar (item 7 de `correcao.md`).
**2016 2ª aplicação: pronta para correção (ENEM 2).** Nesta área não falta nada obrigatório.
Verificador (`manutencao.py --so-verificar`, 22/12): 586 pendências antes e depois (nada mudou nesta sessão).
**Pedido à correção enviado (22/12):** a pedido da Roberta, o pedido de conferir a 2016 2ª aplicação (suspeitas acima,
item 7 da Q52, liberar em `provas_liberadas.txt` ao terminar) foi mandado à sessão de correção já aberta ("ENEM
correção: reconferir 2010 (partes 2 e 3)"), para fazer depois de 2010. Acompanhar em `docs/status/correcao.md`.
**Sessão de download encerrada em 22/12.** Nada rodando, nada sem commit, nada publicado.
**Conferência das aplicações 2016-2026 (26/12, pedido da Roberta):** lista em
`docs/status/listas/aplicacoes_2016_2026.md` (script `docs/status/listas/itens_fora_do_banco.py <ano>`). Só falta a
**2020 digital** (185 questões novas, códigos 687-702); as digitais de 2021 e 2022 usam os itens da impressa. Provas
adaptadas (Braille/Ledor/Libras) trocam poucos itens; não importadas. **Aguarda a Roberta:** importar ou não a 2020
digital (se sim: pedir à back o tipo `digital` e depois extrair aqui). **Roberta decidiu importar (26/12):** pedido anotado em `back.md` e sessão back nova aberta; aguarda "pronto".
**Sessão de download encerrada em 26/12.** Próximo passo da download: quando a back marcar "pronto" na seção do tipo
`digital` em `back.md`, extrair os cadernos da 2020 digital (D1 CD1 nas duas línguas, D2 CD7, ou os que a back
definir), estruturar, importar microdados, rodar `checar.py 2020` e conferir que os anos já importados não mudaram.
**Aviso da back (26/12): tipo `digital` PRONTO; pode extrair.** Detalhes e testes em `back.md`, seção do pedido
`digital` (etapas 1-4). Cadernos: D1 CD1 (o extrator monta no cache um caderno só com as versões inglês e
espanhol) e D2 CD7. Comandos, nesta ordem:
`python3 scripts/extrair_prova_regular.py --ano 2020 --dia 1 --caderno 1 --aplicacao digital`,
`... --dia 2 --caderno 7 --aplicacao digital`, `python3 scripts/estruturar_questoes.py` com os mesmos argumentos,
`python3 scripts/importar_microdados.py --ano 2020` e `python3 scripts/ferramentas/checar.py 2020`.
No teste da back (rascunho): D1 95 questões e 0 alertas; D2 90 e 2 alertas (Q121 e Q173, alternativas em gráfico
em duas colunas, que o estruturador salva como 5 imagens); microdados 95/95 e 90/90. O `checar.py` não foi rodado.
Nada rodando, nada sem commit, nada publicado. Também anotado no `revisao.md` (26/12) o pedido
de atualizar a linha da 2016 2ª aplicação no `plano.md`. Verificador 26/12: 585 pendências (586 em 22/12; a queda veio
de commits de outras sessões; esta conferência não mudou dados).

**2020 digital: extraída, estruturada e importada (26/12). PRONTA PARA CORREÇÃO (ENEM 2).** Não está em
`provas_liberadas.txt` (a correção libera). Arquivos: `data/enem/2020/digital_D1_CD1.json` (95 questões; o caderno
junta as versões com inglês e com espanhol) e `digital_D2_CD7.json` (90), imagens em `data/enem/2020/img/`,
oficiais em `data/enem/oficial/2020_digital_D1_CD1.json` e `..._D2_CD7.json`.
- Extração: D1 0 alertas; D2 2 alertas (Q121 e Q173, alternativas em gráfico em duas colunas), resolvidos pelo
  estruturador (5 alternativas em imagem). Alternativas em imagem no D2: Q101 Q121 Q123 Q143 Q158 Q159 Q163 Q164
  Q173 Q174 Q178 Q180. Q121 marcada "fórmula recortada como imagem". Todas com 5 alternativas e gabarito, menos D2
  Q157 (anulada, sem gabarito).
- Microdados: 95/95 e 90/90 associadas (códigos LC 691, CH 687, CN 699, MT 695). Escala da regular 2020 reaproveitada
  e conferida em 500 (D1) e 483 (D2) candidatos da digital, erro máx. 0,053, nenhum acima de 1 ponto. Descartadas da
  nota: D1 Q34 e D2 Q157. Os 5 arquivos oficiais de 2020 já existentes (regular, reaplicação, escala) ficaram iguais
  byte a byte (conferido com `md5sum`).
- Suspeitas do `checar.py 2020` (só digital; D1 nenhuma): D2 Q091 (figuras seguidas; rótulo), Q107 Q111 Q118 Q125
  Q129 Q136 Q138 Q146 Q147 Q151 Q152 (rótulo), Q115 Q175 (figuras seguidas), Q143 (figuras seguidas; borda f2; rótulo).
- Verificador: 586 pendências depois (585 no relatório anterior, de 22/12; não rodei antes nesta sessão). A nova é
  D2 Q162 "palavras coladas" ("horaspordia,20máquinasdeummodeloantigo..."). Imagens órfãs: 35 → 90 (55 da digital,
  recortes de alternativas que sobraram). Os dois casos foram anotados para a back em `problemas-front-back.md` (Back).
  Não apaguei as órfãs: **decisão da Roberta (26/12): fica para a back.**

**O que já se sabe da 2016 2ª aplicação** (19/12):
- Cadernos: D1 **CD2 amarelo** e D2 **CD7 azul**. O CD1 azul não serve: na página do Inep, o link do gabarito dele
  aponta para o gabarito rosa do 2º dia (erro do site; não montar o link à mão).
- PDFs e gabaritos em `.cache/enem/2016/segunda/` (fora do git). 32 páginas cada, 628,1 x 826,5 pt (perfil de 2016).
- **Gabaritos 100% iguais aos microdados**: códigos 337/357 (CH amarela), 332/352 (CN amarela), 341/361 (LC azul),
  346/366 (MT azul). Os grupos 331-349 e 351-370 têm as mesmas questões. A PPL 2016 já importada não tem código.
- **D1 Q52 anulada** ("Anulado" no PDF; "X" no `ITENS_PROVA`).
- **Aviso:** `ler_gabarito` no gabarito do 2º dia (`GAB_ENEM_2016_DIA_2_07_AZUL_2.pdf`) devolve uma resposta falsa a
  mais, `2: "A"` em "comum". O resto bate (85 + 5 de línguas). Ignorar essa entrada; aviso já está em `docs/status/back.md`.
- `ITENS_PROVA_2016` numera LC 1-45, CH 46-90, CN 91-135, MT 136-180; o caderno de 2016 usa CH 1-45, CN 46-90,
  LC 91-135, MT 136-180.

**O que falta de 1998 a 2015 (nesta área):**
- Nada obrigatório. Todas as provas publicadas pelo Inep estão importadas: 1998-2008 (1 caderno amarelo por ano,
  `regular_D1_CD1`, extraído pela back em 20/12), 2009 regular, 2010 regular e 2ª aplicação, 2011-2013 regular e PPL,
  2014 regular, PPL e 3ª aplicação, 2015 regular e PPL.
- Não existem no Inep: 2ª aplicação de 2009 (só a regular e os cadernos ledor); gabarito separado da PPL 2011 (veio do
  `ITENS_PROVA`).
- **Opcionais, não pedidos:** outros cadernos de cor da PPL 2015 (D1 CD10-12, D2 CD14-16; o CD14 não tem gabarito publicado).
  São as mesmas questões em outra ordem; não acrescentam questões ao banco.
- Correção (fora desta área): 2009 e 2011-2015 corrigidos; 2010 e 1998-2008 em correção, com pedidos à back.

## Arquivos que esta área produziu (no repositório)
- `docs/status/listas/gabaritos_1998_2008.json`: 63 respostas por ano (prova amarela), nenhuma anulada. Fonte: PDF de
  gabarito dentro do pacote de microdados de cada ano, conferido 63/63 com `TX_GABARITO_OBJETIVA` (`CO_PROVA` "A" até
  2004, "1" de 2005 em diante). 2008: o PDF é imagem, foi lido na imagem e conferido.
- `docs/status/listas/habilidades_1998_2008.json` (script `docs/status/listas/habilidades_relatorio.py <ano>`):
  habilidade da matriz antiga (5 competências, 21 habilidades) por questão, tirada dos relatórios pedagógicos do Inep.
  63 por ano; 2004 tem 62.
  - Confirmados: 1998 (tabela própria), 1999 (está no relatório de **2000**, seção 4.4; o PDF de 1999 não traz a análise
    dos itens), 2003, 2007, 2008.
  - Inferidos (em branco no relatório; regra "cada habilidade em 3 questões"): 2005 Q36 = H16; 2006 Q53 = H3.
  - Duvidosos (erro no próprio relatório; pedido de revisão humana em `docs/status/revisao.md`): 2000 (uma das H18 em
    Q17/Q29/Q31/Q33 é H19), 2001 (uma das H8 em Q7/Q13/Q17/Q47 é H16), 2002 (uma das H2 em Q3/Q12/Q13/Q61 é H3), 2004
    (Q22 sem número: é H5 ou H16, e uma das H18 em Q21/Q23/Q24/Q49 é a outra).

## Fontes e caminhos (para refazer)
- Provas 1998-2008: `https://download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf` →
  `.cache/enem/<ano>/<ano>_amarela.pdf` (A4, texto selecionável, 63 questões + redação no mesmo caderno).
- Microdados: `URL_MICRODADOS` em `scripts/importar_microdados.py`. Gabaritos, dicionários e relatórios pedagógicos de
  1998-2008 foram tirados do zip sem baixá-lo inteiro (`ArquivoRemoto`) para `.cache/enem/<ano>/microdados/`.
  O pacote de 2004 tem o gabarito com nome errado (`ENEM_2005_GAB1_AMARELA.pdf`), mas o conteúdo é de 2004.
- Páginas do Inep: `www.gov.br/inep/.../enem/provas-e-gabaritos/<ano>` (sem "www" o endereço não resolve daqui).
- Tudo em `.cache/` refaz-se com `baixar()` e `importar_microdados.py`.

## Pendências ligadas a 2010 (correção ainda aberta)
- Suspeitas do checar.py: regular D1 Q019 Q043 Q048 Q053 Q062 Q067 Q068 Q069 Q071 Q074 Q082; regular D2 Q091 Q095 Q100
  Q105 Q108 Q111 Q119 Q121 Q122 Q124 Q125 Q132 Q135 Q145 Q146 Q148 Q150 Q151 Q152 Q161 Q165 Q168 Q174 Q180; 2ª aplic. D1
  Q004 Q010 Q011 Q013 Q018 Q019 Q024 Q032 Q040 Q051 Q052 Q059 Q063 Q065 Q070 Q072 Q075 Q076 Q080 Q081 Q082 Q083 Q085 Q089;
  2ª aplic. D2 Q091 Q094 Q095 Q103 Q107 Q108 Q110 Q115 Q120 Q127 Q135 Q140 Q144 Q146 Q147 Q155 Q165 Q168 Q169 Q175 Q176
  Q177 Q180.
- Além do checar: 2ª aplic. D1 Q58 vazia; D2 "Q9" falsa (apagar), Q109 e Q111 vazias; perda de texto D1 Q10 Q59 e D2
  Q108 Q112-114 (anotado para a back). Avisos "texto difere do PDF" com ligaduras (ﬁ/ﬂ) são alarme falso.
- Descartadas da nota pelo INEP: regular D1 Q21 Q22 Q25 Q55 Q67 Q70 Q72; regular D2 Q114 Q117 Q128 Q152 Q163 Q180;
  2ª aplic. D1 Q15; 2ª aplic. D2 Q117 Q125 Q140 Q145 Q149 Q163 Q164 Q173 Q180.

## Avisos técnicos que continuam valendo
- Escala não conferida em provas sem candidatos na amostra (2010 2ª aplic. D2, 2011 2ª aplic., 2014 3ª aplic., PPLs
  2012-2014 em parte). Na 2011 regular, a escala de CN não foi reproduzida nem gravada (pendência da back).
- `amostra_dirigida` lê o arquivo de resultados pela rede e pode levar ~1 h por ano sem achar candidatos de códigos novos.
  Se parar no meio, apagar `.cache/enem/<ano>/microdados/amostra_codigos_*` antes de rodar de novo. Sugestões (não
  aplicadas): gravar em arquivo temporário e renomear no fim; aceitar a escala sem conferir quando não houver candidatos.
- Mudança feita fora da área, autorizada pela Roberta: `scripts/importar_microdados.py` (~linha 398) usa
  `r.get("TP_LINGUA")` (2009 não tem a coluna); `item_adaptado` usa `r.get("IN_ITEM_ADAPTADO")` (não existe até 2012).
