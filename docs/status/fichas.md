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
