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
- 14/12/2026: scripts/comum.py: links reais de 2011-2015 na tabela URLS_ATE_2019 (só dados). 2015 regerado: só o campo "fonte" mudou (conferido no diff; imagens iguais).
- 14/12/2026: 2013, 2012 e 2011 (só regular) extraídos e estruturados; microdados ainda não rodados (não marcar como pronto ainda).
  - 2013: regular CD1/CD7 azul; 2ª aplicação D1 CD3 branco, D2 CD6 cinza (o INEP publica a prova do 2º dia com "D1" no nome). 0 "(cid:". Suspeitas checar.py (38): PPL D1 Q009 Q022 Q046 Q063 Q067; PPL D2 Q092 Q117 Q138 Q146 Q158 Q169 Q175 Q180; regular D1 Q001 Q046 Q047 Q049 Q054 Q064 Q065 Q068 Q083 Q085 Q087; regular D2 Q114 Q122 Q137 Q141 Q142 Q145 Q152 Q160 Q164 Q166 Q168 Q172 Q178 Q180.
  - 2012: regular CD1/CD7 azul; 2ª aplicação D1 CD3 branco, D2 CD6 cinza. 0 "(cid:". Suspeitas (36): PPL D1 Q046 Q055 Q068 Q072 Q076; PPL D2 Q096 Q115 Q136 Q143 Q145 Q149 Q150 Q155 Q171 Q177 Q179; regular D1 Q058 Q067 Q069 Q073 Q077 Q079 Q085 Q089; regular D2 Q108 Q110 Q126 Q130 Q141 Q149 Q154 Q159 Q161 Q166 Q169 Q179.
  - 2011: regular CD1/CD7 azul. 0 "(cid:". Q152, Q155, Q179 (D2) sem alternativas em texto (alternativas são figuras). Suspeitas (23): D1 Q011 Q050 Q058 Q060 Q063 Q077 Q081 Q084; D2 Q093 Q101 Q107 Q112 Q124 Q137 Q142 Q144 Q149 Q152 Q154 Q158 Q169 Q172 Q175.
- Pendências para a sessão back (precisam de código novo):
  - 2011 2ª aplicação (PPL_ENEM_2011_03_BRANCO / 06_CINZA): INEP não publica gabarito separado; D1 CD3 tem página 623,1 pt (cairia no perfil "2018a", não medido). Possível fonte do gabarito: ITENS_PROVA dos microdados.
  - 2010: gabarito só como "prova com gabarito" (marcado no caderno, sem tabela de texto); páginas de 608,9/655,9 pt (perfil novo); 2ª aplicação sem gabarito.
  - 2009: gabarito único por dia com os 4 cadernos lado a lado (ler_gabarito não separa colunas); há questões "Anulado".
