# Situação: sessão download

- 10/12/2026: 2016 já importado e publicado (sessão coordenadora). Próximo ano: 2015.
- 14/12/2026: 2015: pronto para correção.
  - Cadernos: regular D1 CD1 azul, D2 CD7 azul; 2ª aplicação (PPL) D1 CD9 e D2 CD13 (capas da PPL sem cor impressa, por isso "?" no extrator; usado o primeiro caderno comum de cada dia).
  - Perfil de página "2016" serve (628,1 pt); nenhum código mudou.
  - 0 "(cid:"; 90/95 questões por prova; todas com gabarito e 5 alternativas; nenhuma anulada.
  - Microdados: 90/90 e 95/95 associadas nas 4 provas; nenhuma divergência de gabarito. Escala reproduzida (erro máx. 0,055). A 1ª tentativa caiu por "Connection reset" do INEP; a 2ª passou.
  - Alertas do extrator: regular D1 pág. 28 curva cortada entre recortes; PPL D2 pág. 24 curva cortada; regular D2 Q180 e PPL D2 Q179 "fórmula recortada como imagem".
  - Suspeitas do checar.py (39): PPL D1 Q004 Q046 Q049 Q051 Q052 Q059 Q067 Q073 Q082 Q086 Q090; PPL D2 Q134 Q137 Q139 Q149 Q151 Q167 Q168 Q178; regular D1 Q027 Q050 Q059 Q068 Q069 Q070 Q084 Q088 Q090; regular D2 Q131 Q136 Q137 Q147 Q148 Q153 Q154 Q158 Q163 Q169 Q174.
  - Pendência: outros cadernos da PPL (D1 CD10-12, D2 CD14-16; CD14 sem gabarito publicado) não importados.
- 14/12/2026: 2014: pronto para correção.
  - Cadernos: regular D1 CD1 azul, D2 CD7 azul; 2ª aplicação (PPL) D1 CD3 branco, D2 CD6 cinza (único caderno publicado por dia).
  - Código: perfil novo "2014" em scripts/extrair_prova_regular.py (regular D1 tem página 639,4 x 837,9; sem ele cairia no perfil 2024). Conferido antes/depois para larguras 566,9/623,1/628,1/636,6/639,4 em 2014-2026: só (2014, 639,4) muda, de "2024" para "2014". Nota para a sessão back.
  - Microdados: 90/90 e 95/95 associadas; nenhuma divergência de gabarito; escala reproduzida (erro máx. 0,052). O INEP descartou da nota: regular D1 Q51 e Q53; regular D2 Q126 e Q159. PPL D1: nenhum candidato na amostra para conferir a escala.
  - 19 "(cid:" na PPL D1 (glifos fora da tabela do fontes_cff.py; não mexi): Q54 (cid:314 "→", cid:239 "−"), Q73 ("10(cid:239)9" = "−"; "(cid:525)(cid:152)" = "Ω·"), Q77 (cid:525 "Ω"), Q78 (cid:237 "−"), Q84 (cid:314 "→"), Q85 (cid:237 "−"), Q88 (cid:237 "−"). Leitura pelo PDF; conferir na correção.
  - Alertas do extrator: regular D1 Q16 e PPL D1 Q87 com 3 alternativas no texto; PPL D2 pág. 28 curva cortada.
  - Suspeitas checar.py (38): PPL D1 Q003 Q014 Q017 Q048 Q049 Q054 Q073 Q077 Q084 Q085; PPL D2 Q100 Q110 Q137 Q138 Q148 Q151 Q153 Q160 Q166 Q167 Q171 Q176 Q179; regular D1 Q009 Q057 Q059 Q061 Q072 Q082; regular D2 Q096 Q146 Q151 Q155 Q160 Q165 Q166 Q169 Q176.
  - Pendência: "terceira aplicação" de 2014 (2014_PV_terceira_aplicacao_D1_CD3 / D2_CD6, com gabarito) não importada.
- 14/12/2026: scripts/comum.py: links reais de 2011-2015 na tabela URLS_ATE_2019 (só dados). 2015 regerado: só o campo "fonte" mudou (conferido no diff; imagens iguais).
- 14/12/2026: 2013: pronto para correção. Microdados: 90/90 e 95/95 associadas; nenhuma divergência de gabarito; escala reproduzida (erro máx. 0,062). INEP descartou da nota a Q126 da 2ª aplicação D2. 2ª aplicação: nenhum candidato na amostra para conferir a escala.
- 14/12/2026: 2012: pronto para correção. Microdados: 90/90 e 95/95 associadas nas 4 provas; nenhuma divergência de gabarito; nenhuma descartada; escala reproduzida (erro máx. 0,052). Aviso: 2ª aplicação D1 CH conferida em só 41 candidatos, erro máx. 1,45 (1 candidato acima de 1 ponto).
- 14/12/2026: 2011: pronto para correção (só regular). Microdados: 90/90 e 95/95 associadas; nenhuma divergência de gabarito; INEP descartou da nota a Q71 (D1, CN). Escala CH/LC/MT reproduzida (erro máx. 0,054); escala CN NÃO reproduzida (1446 de 1500 candidatos com erro > 1 ponto), não gravada. Pendência para a sessão back.
- 14/12/2026: scripts/importar_microdados.py (código da sessão back, mudança mínima): (1) item_adaptado usa r.get("IN_ITEM_ADAPTADO") porque a coluna não existe até 2012; (2) se o pacote não traz o PDF da matriz de referência (2011), mantém data/enem/matriz_referencia.json em vez de parar. Anos com coluna/PDF seguem o mesmo caminho de antes; não reexecutei anos anteriores para confirmar.
  - 2013: regular CD1/CD7 azul; 2ª aplicação D1 CD3 branco, D2 CD6 cinza (o INEP publica a prova do 2º dia com "D1" no nome). 0 "(cid:". Suspeitas checar.py (38): PPL D1 Q009 Q022 Q046 Q063 Q067; PPL D2 Q092 Q117 Q138 Q146 Q158 Q169 Q175 Q180; regular D1 Q001 Q046 Q047 Q049 Q054 Q064 Q065 Q068 Q083 Q085 Q087; regular D2 Q114 Q122 Q137 Q141 Q142 Q145 Q152 Q160 Q164 Q166 Q168 Q172 Q178 Q180.
  - 2012: regular CD1/CD7 azul; 2ª aplicação D1 CD3 branco, D2 CD6 cinza. 0 "(cid:". Suspeitas (36): PPL D1 Q046 Q055 Q068 Q072 Q076; PPL D2 Q096 Q115 Q136 Q143 Q145 Q149 Q150 Q155 Q171 Q177 Q179; regular D1 Q058 Q067 Q069 Q073 Q077 Q079 Q085 Q089; regular D2 Q108 Q110 Q126 Q130 Q141 Q149 Q154 Q159 Q161 Q166 Q169 Q179.
  - 2011: regular CD1/CD7 azul. 0 "(cid:". Q152, Q155, Q179 (D2) sem alternativas em texto (alternativas são figuras). Suspeitas (23): D1 Q011 Q050 Q058 Q060 Q063 Q077 Q081 Q084; D2 Q093 Q101 Q107 Q112 Q124 Q137 Q142 Q144 Q149 Q152 Q154 Q158 Q169 Q172 Q175.
- Pendências para a sessão back (precisam de código novo):
  - 2011 2ª aplicação (PPL_ENEM_2011_03_BRANCO / 06_CINZA): INEP não publica gabarito separado; D1 CD3 tem página 623,1 pt (cairia no perfil "2018a", não medido). Possível fonte do gabarito: ITENS_PROVA dos microdados.
  - 2010: gabarito só como "prova com gabarito" (marcado no caderno, sem tabela de texto); páginas de 608,9/655,9 pt (perfil novo); 2ª aplicação sem gabarito.
  - 2009: gabarito único por dia com os 4 cadernos lado a lado (ler_gabarito não separa colunas); há questões "Anulado".
- 14/12/2026: links do INEP para as pendências (lidos nas páginas do INEP; base https://download.inep.gov.br/educacao_basica/enem/):
  - 2011 2ª aplicação: ppl/2011/PPL_ENEM_2011_03_BRANCO.pdf (D1), ppl/2011/PPL_ENEM_2011_06_CINZA.pdf (D2); sem gabarito.
  - 2010 regular: provas/2010/dia1_caderno1_azul.pdf, dia2_caderno7_azul.pdf; gabarito só em provas/2010/dia1_caderno1_azul_com_gab.pdf e dia2_caderno7_azul_com_gab.pdf. 2ª aplicação: provas/2010/2010_PV_reaplicacao_PPL_D1_CD1..CD4.pdf e D2_CD5..CD8.pdf; sem gabarito.
  - 2009 regular: provas/2009/dia1_caderno1_azul.pdf, dia2_caderno7_azul.pdf; gabaritos/2009/gabarito_dia1.pdf e gabarito_dia2.pdf (4 cadernos por tabela).
  - Ainda não conferido para 2009: se existe 2ª aplicação. Para 2010 e 2011: se ITENS_PROVA dos microdados traz o gabarito da 2ª aplicação.
- Nada mais ficou só fora do git: PDFs e cache de microdados de 2011-2015 estão em .cache/enem/<ano>/ (refazem-se com baixar() e importar_microdados.py). Logs e saídas do checar.py ficaram no rascunho temporário, e os números que importam já estão acima.
- Fim da sessão download em 14/12/2026: 2015 a 2011 (regular) prontos; 2011 PPL, 2010 e 2009 dependem da sessão back.
- 14/12/2026: gabarito das pendências 2009-2011 pelos microdados (`ITENS_PROVA_<ano>.csv`, em `.cache/enem/<ano>/microdados/`; 2009 e 2010 lidos agora do zip remoto, sem baixar o pacote inteiro):
  - **2011 2ª aplicação:** `ITENS_PROVA_2011` tem 4 provas além das 16 regulares: 134 CH Branco (posições 1-45), 133 CN Branco (46-90), 135 LC Cinza (91-135, 50 itens com inglês/espanhol em 91-95), 136 MT Cinza (136-180). Nenhum item em comum com a regular, nenhum gabarito vazio. As cores batem com PPL_ENEM_2011_03_BRANCO (D1) e _06_CINZA (D2). O dicionário de 2011 NÃO lista esses códigos, então "são a 2ª aplicação" é inferência (forte); conferir umas questões ao importar.
  - **2010:** dicionário oficial marca 85-100 como regular e 101-116 como "REAPLICAÇÃO" (4 cores por área). Gabarito da regular e da 2ª aplicação sai do ITENS_PROVA, sem ler o PDF "com_gab". Falta casar cor com caderno da 2ª aplicação (D1 CD1-CD4, D2 CD5-CD8): conferir na capa do PDF.
  - **2009:** dicionário marca 49-64 como regular e 65-80 como "REAPLICAÇÃO / PPL" (81-84 = ledor). Regular conferida contra gabarito_dia1/2.pdf: 45/45 em todas as áreas (LC Q101 "Anulado" no PDF = "X" no ITENS_PROVA). Ordem do 1º dia diferente: CN 1-45, CH 46-90. LC com 45 itens, sem língua estrangeira. O INEP **não publica** os PDFs da 2ª aplicação de 2009 (página de 2009 só tem a regular e os cadernos ledor), então só a regular é importável.
  - Consequência para a back: em 2009-2011 o gabarito pode vir do ITENS_PROVA; não precisa ler o PDF "com_gab" de 2010 nem a tabela de 4 cadernos de 2009. Continua faltando: perfis de página (2010: 608,9/655,9 pt; 2011 PPL D1: 623,1 pt) e leitura do gabarito a partir do ITENS_PROVA no importador.
- 14/12/2026: 2014 3ª aplicação NÃO importada: mesmos cadernos (D1 CD3, D2 CD6) da PPL já importada; o nome de arquivo colidiria. Pedido anotado em `docs/status/back.md`. A área download fica parada até a back responder (2014 3ª, 2011 2ª, 2010, 2009).
- 15/12/2026: 2009 regular: links em `URLS_ATE_2019` (gabarito pelo ITENS_PROVA). Extração bloqueada: página de 595 pt sem perfil (D1 para; D2 caía no perfil 2023 por causa de uma página de 566 pt e saía errado, saída apagada). Pedido em `docs/status/back.md`.
- 16/12/2026: 2009 regular e 2010 (regular e 2ª aplicação) extraídos e estruturados (passo 1 de 3; falta importar microdados e rodar checar.py).
  - Regulares iguais ao teste da back: 2009 D1 90 questões, 87 com 5 alternativas, 16 a revisar, Q42 e Q73 vazias (Q45 também incompleta, já anotado pela back para a correção); 2009 D2 90/90, 9 a revisar, Q101 sem gabarito (anulada); 2010 D1 90/90, 16 a revisar; 2010 D2 95/95, 19 a revisar.
  - 2010 2ª aplicação: D1 90 questões (89 com 5 alt., Q58 vazia, 73 a revisar); D2 96 (1 "Q9" falsa, Q109 e Q111 vazias, 65 a revisar). Dos avisos "texto difere do PDF": 106 são só ligaduras (o PDF tem "ﬁ/ﬂ", o texto tem "fi/fl": alarme falso) e muitos outros só "Ra" a mais no PDF. Perda real de texto: D1 Q10, Q59; D2 Q108, Q112, Q113, Q114 (mais de 3 questões: anotado para a back).
- 16/12/2026: microdados 2010 importados (`data/enem/oficial/2010_*`). Regular D1 90/90, D2 95/95; 2ª aplicação D1 90/90 (CH 101, CN 105: azul, confirma a cor do caderno), D2 95/96 (a "Q9" falsa fica sem par; LC 111, MT 115). Nenhuma divergência de gabarito. Escala reproduzida (erro máx. 0,052). Descartadas da nota pelo INEP: regular D1 Q21 Q22 Q25 Q55 Q67 Q70 Q72; regular D2 Q114 Q117 Q128 Q152 Q163 Q180; 2ª aplic. D1 Q15; 2ª aplic. D2 Q117 Q125 Q140 Q145 Q149 Q163 Q164 Q173 Q180. 2ª aplic. D2: escala conferida em 0 candidatos (nenhum na amostra).
- 16/12/2026: microdados 2009 PARARAM: `importar_microdados.py` linha ~398 lê `r["TP_LINGUA"]`, coluna que não existe no ITENS_PROVA de 2009 (KeyError). Correção de uma linha: `r.get("TP_LINGUA")`.
- 16-18/12/2026: **2009 regular e 2010 (regular e 2ª aplicação): prontos para correção.**
  - Microdados 2009 (após a correção de uma linha abaixo): 90/90 e 90/90 associadas; nenhuma divergência de gabarito; escala reproduzida (erro máx. 0,054). Descartadas da nota pelo INEP: D1 Q27 Q31; D2 Q101 (anulada) Q171 Q180.
  - `scripts/importar_microdados.py` (código da back, mudança mínima autorizada pela usuária): linha ~398 usa `r.get("TP_LINGUA")`; anos com a coluna seguem iguais.
  - Suspeitas do checar.py (111): 2009 D1 Q002 Q012 Q013 Q014 Q016 Q019 Q022 Q024 Q028 Q034 Q039 Q043 Q045 Q074 Q086; 2009 D2 Q094 Q105 Q109 Q125 Q128 Q137 Q140 Q144 Q147 Q149 Q159 Q164 Q174 Q179; 2010 regular D1 Q019 Q043 Q048 Q053 Q062 Q067 Q068 Q069 Q071 Q074 Q082; 2010 regular D2 Q091 Q095 Q100 Q105 Q108 Q111 Q119 Q121 Q122 Q124 Q125 Q132 Q135 Q145 Q146 Q148 Q150 Q151 Q152 Q161 Q165 Q168 Q174 Q180; 2010 2ª aplic. D1 Q004 Q010 Q011 Q013 Q018 Q019 Q024 Q032 Q040 Q051 Q052 Q059 Q063 Q065 Q070 Q072 Q075 Q076 Q080 Q081 Q082 Q083 Q085 Q089; 2010 2ª aplic. D2 Q091 Q094 Q095 Q103 Q107 Q108 Q110 Q115 Q120 Q127 Q135 Q140 Q144 Q146 Q147 Q155 Q165 Q168 Q169 Q175 Q176 Q177 Q180.
  - Além do checar: 2009 D1 Q42, Q45, Q73 sem alternativas completas; 2010 2ª aplic. D1 Q58 vazia, D2 "Q9" falsa (apagar), Q109 e Q111 vazias; perdas de texto anotadas para a back (D1 Q10 Q59; D2 Q108 Q112-114).
  - O banco (`gerar_banco.py`) não foi regenerado nesta sessão.
  - Falta na área download: 2011 2ª aplicação e 2014 3ª aplicação (esperando a back).
- 18/12/2026: **2011 2ª aplicação (D1 CD3, D2 CD6) e 2014 3ª aplicação (D1 CD3, D2 CD6): extraídos e estruturados** (commit "download: 2011 2ª aplicação e 2014 3ª aplicação extraídas e estruturadas"). Números iguais ao teste da back:
  - 2011 D1 90 questões (Q85 sem 5 alt., 4 a revisar); 2011 D2 95 (Q153 Q163 Q167 Q180 sem 5 alt., 38 a revisar).
  - 2014 3ª D1 90 (2 a revisar; "(cid:" em Q53 Q56 Q62 Q73 Q80); 2014 3ª D2 95 (Q99 Q100 sem 5 alt., 8 a revisar; "(cid:" em Q95 Q126 Q174).
- 18/12/2026: **(CONCLUÍDO, ver entrada seguinte) microdados de 2011 e 2014.**
  - 1ª tentativa (`timeout 2400`) parou nas duas sem gravar os arquivos das provas novas. As escalas foram regravadas sem mudança. Motivo: a amostra dirigida lê o arquivo de resultados pela rede e não achou 40 candidatos dos códigos novos em 40 min.
  - Os caches parciais `amostra_codigos_*` foram apagados. Defeito anotado em `docs/status/back.md`.
  - 2ª tentativa iniciada às ~16h50 de 18/12, as duas em paralelo, `timeout 7000`; logs em `micro2_<ano>.log`, no scratchpad da sessão (temporário).
  - **Para retomar (sessão nova):**
    1. Ver se ainda roda: `pgrep -af importar_microdados`. Se rodando, parar e esperar o aviso.
    2. Se acabou, conferir `ls data/enem/oficial/ | grep -E "2011_reap|2014_terc"`; devem existir 4 arquivos novos.
    3. Se não existirem, rodar de novo: `python3 scripts/importar_microdados.py --ano 2011` (depois 2014). Antes, apagar `.cache/enem/<ano>/microdados/amostra_codigos_*` que tenha os códigos novos (133-136 / 223-230) e possa estar pela metade.
    4. Conferir `git diff data/enem/oficial/`: nenhum arquivo `regular`/`reaplicacao` antigo de 2011/2014 pode mudar. Se mudar, parar e avisar a usuária.
    5. Rodar `python3 scripts/ferramentas/checar.py 2011` e `2014`, registrar aqui as suspeitas dos 4 cadernos novos como "pronto para correção" (com a lista acima de questões sem 5 alt. e "(cid:"), commit e push.
  - Depois disso a área download não tem importação pendente. Opcionais não pedidos: 2016 2ª aplicação (escolas ocupadas) e outros cadernos de cor da PPL.
- 18/12/2026: **Nova tarefa (decisão da Roberta): baixar as provas de 1998 a 2008, questões e redações**, depois de terminar os microdados 2011/2014 acima. Passos:
  1. Achar os PDFs no site do Inep (via WebSearch; ainda não confirmado que estão lá).
  2. Baixar com `baixar()` para `.cache/`.
  3. Pedir à back o que faltar para extrair (já registrado em `docs/status/problemas-front-back.md`, Back).
- 18/12/2026: **2011 2ª aplicação e 2014 3ª aplicação: prontos para correção.**
  - Microdados: 2011 2ª aplic. D1 90/90 (CH 134, CN 133), D2 95/95 (LC 135, MT 136); 2014 3ª aplic. D1 90/90 (CH 228/223, CN 227/224), D2 95/95 (LC 229/225, MT 230/226). Nenhuma divergência de gabarito. As provas antigas de 2011 e 2014 não mudaram (`git status` só mostra os 4 arquivos novos).
  - Descartadas da nota pelo INEP: 2011 2ª D1 Q14 Q24 Q44 Q60 Q73 Q75; 2011 2ª D2 Q93-espanhol Q103 Q126 Q144 Q151 Q153 Q155 Q163 Q168. 2014 3ª: nenhuma.
  - Escala não conferida nas provas novas: a amostra dirigida leu 5,4 milhões de linhas (2011) e 6 milhões (2014, o limite) e não achou nenhum candidato desses códigos.
  - Suspeitas do checar.py: 2011 2ª D1 Q50 Q51 Q73 Q77 Q85; 2011 2ª D2 Q104 Q124 Q126 Q135 Q137 Q144 Q153 Q156 Q159 Q163 Q167 Q170 Q171 Q172 Q174 Q177 Q180; 2014 3ª D1 Q5 Q32 Q49 Q62 Q64 Q66 Q74; 2014 3ª D2 Q97 Q101 Q106 Q110 Q121 Q126 Q149 Q152 Q169 Q170 Q173 Q174 Q176.
  - Além do checar: questões sem 5 alternativas (2011 2ª D1 Q85; D2 Q153 Q163 Q167 Q180; 2014 3ª D2 Q99 Q100) e "(cid:" no texto (2014 3ª D1 Q53 Q56 Q62 Q73 Q80; D2 Q95 Q126 Q174).
  - O banco (`gerar_banco.py`) não foi regenerado nesta sessão.
  - Próxima tarefa da área download: provas de 1998 a 2008 (entrada acima).
- 18/12/2026 (fim da sessão, antes do /clear): **resumo para retomar.**
  - Nada rodando. Tudo commitado e enviado. Importações feitas: 2009, 2010 (regular e 2ª aplic.), 2011 2ª aplic., 2014 3ª aplic. Todas estão prontas para correção (listas nas entradas acima).
  - Próxima tarefa: provas de 1998-2008 (questões e redações). A Roberta ainda não confirmou o início. Primeiro passo: WebSearch na página "Provas e gabaritos" do Inep. Ainda não se sabe se tem esses anos.
  - Sugestões feitas nesta sessão (não aplicadas):
    1. `amostra_dirigida` gravar num arquivo temporário e renomear no fim (`docs/status/back.md`).
    2. Para provas sem candidatos na amostra (2011 2ª, 2014 3ª), aceitar a escala sem conferir, em vez de ler 6 milhões de linhas pela rede: cerca de 1 h por ano.
    3. Os itens 1998-2008 e matrizes múltiplas estão em `docs/status/problemas-front-back.md` (Back).
  - Mudança feita fora da área (autorizada pela Roberta): `scripts/importar_microdados.py`, linha ~398, `r.get("TP_LINGUA")`.
- 18/12/2026: **1998-2008: PDFs baixados** (passo 1 e 2 da tarefa nova; a Roberta autorizou o início).
  - Fonte: páginas `provas-e-gabaritos/<ano>` do Inep (www.gov.br; sem "www" o endereço não resolve daqui). Cada ano tem **um só arquivo**: `https://download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf` (caderno amarelo, o da correção oficial até 2008). Sem gabarito separado, sem outras cores, sem 2ª aplicação.
  - Baixados com `baixar()` em `.cache/enem/<ano>/<ano>_amarela.pdf` (fora do git). Todos têm texto selecionável; página A4 (595 x 842 pt), perfil novo para a back.
  - Páginas: 1998 21, 1999 19, 2000 13, 2001 12, 2002 23, 2003 23, 2004 22, 2005 23, 2006 20, 2007 20, 2008 20. A redação está no mesmo caderno (proposta nas primeiras páginas ou no fim).
  - **O gabarito NÃO está nos PDFs** (a palavra só aparece nas instruções da capa). Próximo passo: ver se os microdados de 1998-2008 do Inep trazem o gabarito (como o ITENS_PROVA fez em 2009-2011); se não, procurar gabarito oficial em outra página do Inep.
  - Formato antigo: 63 questões num dia só (contagem por ano a conferir na extração) e matriz de 5 competências / 21 habilidades (já anotado em `problemas-front-back.md`, Back).
- 18/12/2026: **1998-2008: gabarito encontrado e conferido.**
  - Cada pacote de microdados (`microdados_enem_<ano>.zip`, mesmo link de `URL_MICRODADOS`) traz a pasta "PROVAS E GABARITOS" com a prova amarela e o **gabarito amarelo em PDF**. Lidos sem baixar o pacote (`ArquivoRemoto`); gabaritos e dicionários gravados em `.cache/enem/<ano>/microdados/` (fora do git).
  - Conferência: os microdados trazem `TX_GABARITO_OBJETIVA` por candidato e `CO_PROVA` (cor: "A" = amarela até 2004; "1" = Prova 1 amarela de 2005 em diante). 1998-2007: PDF e microdados batem 63/63 em todos os anos. 2008: o PDF do gabarito é imagem; lido na imagem, bate 63/63 com o código "1".
  - Resultado no repositório: `docs/status/listas/gabaritos_1998_2008.json` (63 respostas por ano, nenhuma anulada).
  - Cuidados: o pacote de 2004 tem o gabarito com nome errado (`ENEM_2005_GAB1_AMARELA.pdf`), mas o conteúdo é de 2004. Formatos diferentes por ano (2006 em linhas horizontais; 2008 imagem): por isso a lista em JSON, para a back não precisar ler esses PDFs.
  - Os pacotes também têm o "Relatório pedagógico" de cada ano (útil para a habilidade de cada questão na matriz antiga de 21 habilidades); não baixado.
  - A área download não tem mais nada de 1998-2008 a buscar: provas, redações (no mesmo caderno) e gabaritos localizados. Próximo passo é da back: perfil de página A4 e extrator para 63 questões num dia (já pedido em `problemas-front-back.md`, Back).
- 18/12/2026: **1998-2008: relatórios pedagógicos baixados** (pedido da Roberta).
  - Tirados do pacote de microdados de cada ano (`ArquivoRemoto`, sem baixar o pacote inteiro) para `.cache/enem/<ano>/microdados/Relatorio_pedagogico_enem_<ano>.pdf` (fora do git; refazem-se do mesmo jeito).
  - Todos com texto selecionável. Páginas: 1998 77, 1999 174, 2000 161, 2001 155, 2002 192, 2003 198, 2004 174, 2005 188, 2006 181, 2007 201, 2008 307.
  - Tabela habilidade → questões (prova amarela), achada por busca automática, ainda não lida por inteiro:
    - 2008 pág. 148: "Questões (prova amarela)" por habilidade, com as 5 competências (ex.: H1 = Q22, Q44, Q50).
    - 2007 pág. 114: "Quadro 18", questões por habilidade, prova amarela.
    - 1998 pág. 19: questões da prova amarela por competência (I, II, ...); conferir se há também por habilidade.
    - 2003 pág. 106: tabela por questão com F/M/D (provavelmente fácil/médio/difícil, não habilidade).
    - 1999-2002 e 2004-2006: não achada pela busca; pode estar em formato que a busca não pegou. Ler o sumário de cada um.
  - Uso: preencher a habilidade da matriz antiga (5 competências, 21 habilidades) nas questões de 1998-2008. Quem extrair as questões (back) ou fizer as fichas decide como usar; o sistema de várias matrizes já está pedido em `problemas-front-back.md` (Back).
- 19/12/2026: **habilidade (matriz antiga) por questão, 1998-2008**, tirada dos relatórios pedagógicos → `docs/status/listas/habilidades_1998_2008.json`.
  - Onde está: seção "Análise pedagógica dos itens"; depois de cada questão vem a linha "Habilidade N" (2001-2008), na ordem da prova amarela.
  - **Confirmados:** 2003 (63 linhas, cada habilidade 3 vezes), 2007 (igual ao Quadro 18, 63/63) e 2008 (igual à tabela da pág. 148, 63/63).
  - **Provisórios** (sequência lida, com desvio na contagem de 3 por habilidade; falta conferir questão por questão): 2001, 2002, 2004, 2005 e 2006 (2005 e 2006 com só 62 linhas).
  - **Não extraídos:** 1998 (tabela pág. 19 e menções "H1".."H21"), 1999 (Anexo 4, pág. 175; análise dos itens, pág. 85), 2000 (a busca não achou).
  - Próximo passo, se a Roberta quiser: resolver os provisórios casando o número da questão com a linha "Habilidade N" na própria página (e não pela ordem), depois 1998-2000.
- 19/12/2026: **habilidades 2001-2008: provisórios resolvidos** (`docs/status/listas/habilidades_1998_2008.json`, script `docs/status/listas/habilidades_relatorio.py`).
  - Método: `pdftotext -layout` liga cada número de questão à sua linha "Habilidade N"; `pypdf` dá a mesma sequência. As faltas foram conferidas nas imagens das páginas.
  - 2001-2008 gravados: 63 questões por ano, exceto 2004 (62; Q22 fica sem habilidade).
  - **Inferidos** (em branco no próprio relatório, preenchidos pela regra "cada habilidade em 3 questões"): 2005 Q36 = H16; 2006 Q53 = H3.
  - **Duvidosos (erro no próprio relatório; precisam de revisão humana comparando a questão com a descrição da habilidade):**
    - 2001: H8 em Q7, Q13, Q17, Q47 e H16 só em Q3, Q35. Uma das H8 deve ser H16.
    - 2002: H2 em Q3, Q12, Q13, Q61 e H3 só em Q6, Q48. Uma das H2 deve ser H3.
    - 2004: Q22 sem número ("Habilidade" em branco). H18 em Q21, Q23, Q24, Q49; H5 só em Q18, Q26; H16 só em Q48, Q50. A Q22 é H5 ou H16, e uma das H18 é a outra.
  - Pedido para a área revisão anotado em `docs/status/revisao.md`.
  - Falta: 1998, 1999 e 2000 (formato diferente).
- 19/12/2026: **habilidades 1998, 1999 e 2000 extraídas.** Com isso os 11 anos estão em `docs/status/listas/habilidades_1998_2008.json` (63 questões por ano; 2004 tem 62).
  - 1998: tabela "questão, habilidade, dificuldade, % de acerto" do próprio relatório; 63/63, cada habilidade 3 vezes.
  - 1999: o PDF do relatório de 1999 no pacote **não traz** a seção "Análise pedagógica dos itens" (pula da pág. 84 para os anexos). A análise de 1999 está no relatório de **2000**, seção 4.4 "A prova do Enem 99" (pág. 80 do arquivo em diante). 63/63, cada habilidade 3 vezes.
  - 2000: relatório de 2000, seção 4.3, linha "Habilidade: N" por questão; 63/63. Erro no próprio relatório: H18 em Q17, Q29, Q31, Q33 e H19 só em Q4, Q24. Duvidoso, anotado para a revisão.
  - Conferido que as seções de 1999 e 2000 seguem a numeração da prova amarela (Q2/Q30/Q63 achadas com o mesmo número na prova).
  - A área download não tem mais pendências de 1998-2008: provas, propostas de redação, gabaritos e habilidades localizados. Próximo passo é da back (extrator para 63 questões, página A4 e matriz antiga).
- 19/12/2026: **2016 2ª aplicação (dez./2016, escolas ocupadas): PDFs baixados e gabaritos conferidos; extração PARADA esperando a back.**
  - Na página do Inep de 2016: arquivos `P2_<nº>_<COR>_..._2016_REG.pdf` (8 cadernos), gabaritos `GAB_ENEM_2016_DIA_<d>_<nº>_<COR>_2.pdf`.
  - Escolhidos (com gabarito próprio): D1 **CD2 amarelo** `educacao_basica/enem/provas/2016/P2_02_AMARELO_CH_CN_2016_REG.pdf` + `educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_1_02_AMARELO_2.pdf`; D2 **CD7 azul** `educacao_basica/enem/provas/2016/P2_07_AZUL_LC_MT_2016_REG.pdf` + `educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_2_07_AZUL_2.pdf`. O CD1 azul não serve: na página, o link do gabarito dele aponta para o gabarito rosa do 2º dia (erro do site).
  - Baixados em `.cache/enem/2016/segunda/` (fora do git). 32 páginas cada, 628,1 x 826,5 pt (mesmo perfil de 2016 regular).
  - Gabarito: `ler_gabarito` lê 90 (D1) e 85 + 5 línguas (D2). No D2 aparece uma entrada falsa "2: A" (ignorar). D1 Q52 anulada.
  - Microdados 2016 (`ITENS_PROVA_2016`, posições LC 1-45, CH 46-90, CN 91-135, MT 136-180): os gabaritos batem 100% com os códigos 337/357 (CH amarela), 332/352 (CN amarela; Q52 = "X" anulada), 341/361 (LC azul) e 346/366 (MT azul). Os grupos 331-349 e 351-370 têm as mesmas questões. A PPL 2016 importada não tem código nos microdados.
  - **Bloqueio:** o sistema só aceita as aplicações regular, reaplicacao, belem e terceira. Reusar "reaplicacao" (rótulo PPL) ou "terceira" (rótulo 3ª aplicação) seria errado. Pedido em `docs/status/back.md`.
  - Depois da back: entradas em `URLS_ATE_2019` (scripts/comum.py) com a aplicação nova, extrair, estruturar, importar microdados, checar.py.
- 20/12/2026 · aviso da back: **tipo de aplicação `segunda` ("2ª aplicação") criado** para a 2016 2ª aplicação. Endereços já em
  `URLS_ATE_2019` (`scripts/comum.py`): `(2016, "segunda", 1, 2)` e `(2016, "segunda", 2, 7)`. Teste da back (fora de `data/`):
  `python3 scripts/extrair_prova_regular.py --ano 2016 --dia 1 --caderno 2 --aplicacao segunda` → 90 questões (1 alerta);
  dia 2 caderno 7 → 95 questões (0 alertas). A extração em `data/`, estruturar, microdados e checar ficam com a download.
