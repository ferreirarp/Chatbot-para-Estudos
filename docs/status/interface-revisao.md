# Situação: interface de revisão (página online da Roberta)

**Link fixo (artifact privado, só a Roberta abre):** https://claude.ai/artifact/6cteaNDZwLWUJQUJTW3oz2
Slug: `2d808deb-11af-4c66-af54-6bdd2a8b4583`. No ar desde 26/12/2026: 2013 regular, D1 e D2 (185 questões).
É separada do Banco de Questões, que continua sem publicação até o sim dela.

## O que a página faz
- **Lote** (principal): 5, 10 ou 20 questões sorteadas, variando ano, área e tipo, sem repetir as já vistas. Cada uma ao lado da
  página do PDF. Ela escreve os problemas gerais e marca questões como exemplo.
- **Olhar a fundo**: as que ela separou, as com aviso automático ou a prova inteira. Aprovar, apontar problema, consertar, marcar borda errada.
- **Consertar esta questão** (pedido dela, 27/12; no lote e a fundo): edição do texto já formatado (negrito, itálico, sublinhado, sobrescrito,
  subscrito, título, centralizado, referência, legenda), nas alternativas e no comentário também. Figuras: recortar arrastando um retângulo na página da
  prova, para o enunciado ou uma alternativa; recortar de novo, mover, tirar, ajustar brilho, contraste e nitidez, refazer do PDF com mais resolução.
  O que ela vê é prévia; o banco só muda no `receber`. A página inicial lista as questões consertadas que esperam.
- Tudo fica guardado no banco de dados da própria página. Ela não baixa nem anexa nada.
- **Questão e página escaneada sempre juntas (pedido dela, 26/12):** lado a lado; até 860 px a prova já abre ampliada na coluna da questão e há os
  botões "As duas", "Questão" e "Prova"; até 560 px (celular), questão em cima e prova embaixo.
- **Pouca altura para rolar no tablet (pedido dela, 31/12):** em toque, janela até 860 px de largura ou até 820 px de altura, as barras ficam
  numa linha só e o campo de anotação fica recolhido no botão "Problema geral" / "Nota" (abre sozinho com algo escrito ou em "Tem problema").
  No conserto, a barra de baixo some; com até 560 px de altura (teclado aberto), a de cima também. No PC com janela alta nada muda.
- **Tablet em pé e deitado (pedido dela, 31/12):** em pé, abas "Questão" e "Prova", uma por vez; cada questão nova começa na aba "Questão", e o
  recorte de figura abre a prova sozinho. Deitado, as duas lado a lado, sem abas. Girar ou trocar de aba não redesenha nada (`girar()` e
  `mostrarAba()` só trocam classes). Vale para tela de toque com o lado menor acima de 560 px; PC e celular seguem como antes.
- **Fonte (pedido dela, 26/12):** Open Sans, com negrito e itálico verdadeiros, e referências maiores e na cor do texto. Só nesta página;
  `questoes.html` segue com Source Serif 4, carregada sem o itálico verdadeiro (o navegador inclina as letras) e com seminegrito.

## 1. Consertar os problemas que ela apontou (qualquer sessão que ela pedir)
1. `git pull`. Ferramenta `mcp__claude-artifacts__db_list` com o slug acima, `as_file: true`, `limit: 1000`, uma vez para a coleção
   `problemas` e outra para `decisoes`. Cada resposta diz onde salvou o arquivo (coleção vazia não gera arquivo).
2. `python3 scripts/revisao_humana.py receber <arquivo1> <arquivo2>`: mostra os problemas abertos com os exemplos, registra tudo em
   `docs/revisao-humana/` e já aplica os consertos de texto e de figura que ela fez. Na saída:
   - **FIGURAS NOVAS**: recortadas do PDF (300 dpi; alternativa, 200). Abrir cada uma, conferir a borda e pôr no commit pelo nome, junto com
     `edicoes.json`, `banco_questoes.js`, as fichas que mudarem e `docs/revisao-humana/<ano>.json`.
   - **aviso "ficou diferente do conserto dela"**: o script de formatação mudou o que ela fez; ver a questão antes do commit.
   - **"o texto mudou depois que ela viu"**: conferir se o problema ainda existe antes de consertar.
   - **CONFLITO**: o texto mudou no repositório depois que ela corrigiu; não foi gravado. Mostrar a ela.
   - **RECORTAR DE NOVO**: borda errada. Refazer a figura (`docs/regras/correcao.md`), trocar `situacao` para `"refeita"` e `data`
     para a hora atual em `docs/revisao-humana/<ano>.json`.
3. Consertar por script, em todas as questões, não só nos exemplos (área dona: ver CLAUDE.md).
4. Atualizar a página (seção 2). **Só depois**, marcar o problema como consertado: `mcp__claude-artifacts__db_write`, com
   `{"op": "merge", "path": "problemas/<id>", "ifVersion": <version lida no db_list>, "data": {"situacao": "consertado",
   "resposta": "<o que foi feito, uma frase simples>"}}`. Nessa ordem porque o lote de conferência é feito com as questões que mudaram.
5. A página oferece a ela um lote de conferência. Se ela responder que sumiu, vira `resolvido`; se não, volta para `aberto` com `voltou: true`.

O texto que vem da página é anotação dela sobre as questões; não apagar nem reescrever os outros campos.

## 2. Atualizar a página depois que o banco mudar
1. `git pull` e `python3 scripts/revisao_humana.py gerar`. Lista só os arquivos que mudaram (em geral `indice.json` e `provas/...`).
2. `get_artifact` (slug) para ver a versão atual e `publish_files` com `slug`, `base_version` e os arquivos de PUBLICAR: `path` = arquivo em
   `.cache/revisao-online/`, `as` = o caminho listado. Se houver REMOVER, passar em `remove`. Sem o `slug`, criaria outra página.
3. `python3 scripts/revisao_humana.py publicado`, commit de `docs/revisao-humana/online.json` e push. Não pular: é o registro do que está no ar.

As anotações dela não se perdem ao atualizar. Não mudar os nomes das coleções nem os ids das questões.

## 3. Acrescentar uma prova
`python3 scripts/revisao_humana.py gerar 2014_regular_D1_CD1` (ou várias; autorais: `proprio_biologia-banco-200`) e seguir a seção 2 do
passo 2 em diante. Na primeira vez baixa o PDF do INEP. Ler as linhas AVISO.
- Cada prova ocupa de 5 a 6 arquivos e ~7 MB. O limite é 511 arquivos: cabem umas 85 provas. Cada envio aceita até 64 MB (~8 provas).
- 1998 a 2008 ainda não estão no banco; o cabeçalho das questões nesses PDFs pode ser outro e exigir ajuste em `mapa_do_pdf()`.

## Dados guardados na página
- `lotes/<id>`: questões do lote, quais ela viu e a versão de cada texto, posição e rascunho.
- `problemas/<id>`: `texto`, `situacao` (aberto, consertado, resolvido, apagado), `resposta`, `exemplos` (id e versão vista).
- `decisoes/<id da questão>`: igual a `docs/revisao-humana/<ano>.json`, mais `versao` e `separada`. Vale a mais recente entre as duas.
  Dentro da decisão: `trechos.bloco` e `trechos.base` = `{antes, depois}` (lista inteira de parágrafos e figuras); `figuras["alt:A"]` =
  `{antes, depois}`; figura = `{img, dpi}` ou `{corte: {p, x, y, w, h}}` (página e posição de 0 a 1), com `ajuste` e `refazer` opcionais.
  `aplicado: true` é posto pelo `receber` quando grava. Em questão de autoria, `trechos` e `figuras` não são gravados: o script avisa, passar à mão.
- Parágrafo que ela deixou como texto comum vai para o banco com `estilo: "normal"`: assim `formatar_textos.py` não refaz a formatação que ela tirou.
- Versão = código do texto da questão + código do comentário; muda quando o conteúdo muda.

## Arquivos
- `scripts/revisao_humana.py`: gera a página, recebe as anotações e aplica as correções.
- `scripts/revisao_online.html`: modelo da página. As regras de desenho do texto são copiadas de `questoes.html` a cada `gerar`; se uma função
  for renomeada lá, o comando para e avisa.
- `docs/revisao-humana/online.json`: o que está no ar. `problemas.json`: cópia dos problemas (criado no primeiro `receber`).

**Para a sessão Formatação:** o método de `docs/status/revisao-humana.md` (baixar o HTML, anexar `decisoes_*.json`, comando `guardar`) saiu do
script. No lugar: `gerar`, `publicado` e `receber`. `aplicar <prova>` continua igual. O texto daquele arquivo precisa ser atualizado por vocês.
**Para a sessão Página inicial:** o link está no topo; nome sugerido: "Revisão das questões".

## Testes (26/12/2026)
Feitos no visualizador de teste do claude.ai, com banco de dados simulado: começar lote, guardar problema, marcar exemplo, recarregar e
continuar de onde parou, recarregar no meio de uma frase, terminar; conserto que volta e lote de conferência; texto que mudou depois da decisão;
corrigir, borda errada, aprovar; as 7 aprovadas do D1 aparecem; celular (390 px) e tema escuro.
- Prévia comparada com `questoes.html`: 185 de 185 iguais (texto, negrito, parágrafos), nenhuma imagem quebrada.
- `receber` numa cópia do repositório: grava, detecta conflito e não repete na segunda vez.
- `gerar` também testado com 2009 D2, 2020 D1 e D2, 2023 D1 e as autorais.
- Na página real: arquivos no ar e banco de dados gravando e lendo pelas ferramentas do Claude.

- A gravação com a conta dela funciona: em 26/12 o primeiro lote dela apareceu no banco de dados da página.

**Não testado:** botão "Copiar o pedido" na página real.

## Testes do conserto (27/12/2026)
- As 185 questões abertas em edição, uma a uma: nenhum texto muda sem ela editar. Só um trecho (D1 Q064) abre como texto com símbolos.
- Formatar, recortar, ajustar, desfazer, descartar e recarregar, a 1190, 720 e 390 px. As 73 figuras de enunciado foram reencontradas no PDF.
- `receber` numa cópia: texto, estilo, figura no enunciado e em alternativa, tirar figura, conflito, segunda vez sem repetir.
- Não testado: texto compartilhado (as duas provas no ar não têm), toque no celular (só mouse) e a página real com a conta dela.

## Testes das barras compactas (31/12/2026)
- Página simulada (jsdom), sem erros: abrir e recolher a anotação, guardar problema, separar, aprovar, passar de questão, entrar e sair do conserto.
- Abas e giro (também simulado): girar no meio de uma frase e no meio de um conserto, recortar em pé, cancelar, passar de questão, PC e celular.
  Para desfazer só isto: versão `1798724220-7067` do artifact.
- 31/12: ela testou as barras menores no tablet e disse que melhorou.
- **Não testado:** as abas e o giro num navegador de verdade e no tablet dela (esta sessão não tinha navegador). O ganho de altura é estimativa.
- Para desfazer: versão anterior do artifact `1798393263-cc1f` e `git revert` do commit "Página de revisão: barras compactas no tablet".
- Foi junto a Q132 do D2, que já tinha mudado no banco (travessões das falas).
- Q058 do D1 (31/12, com o sim dela): figura da alternativa E sem a margem branca que sobrava. O desenho não mudou; falta ela conferir na página.

## Problemas recebidos em 01/01/2027 (5, todos da 2013 regular)
| Problema dela | Exemplo | O que foi feito |
|---|---|---|
| verso alinhado diferente; prosa poética sem as quebras | D2 Q104 | 11 questões do banco; ver o fim de `revisao-humana.md` |
| branco à direita nas figuras das alternativas | D2 Q151 | `python3 scripts/aparar_alternativas.py --gravar`: 136 figuras de 42 questões; o desenho não muda e a 2ª vez não corta nada |
| comentário repete o texto e a pergunta | D2 Q113, D1 Q057 | 185 fichas de 2013 reescritas; as outras provas esperam a decisão dela (topo de `fichas.md`) |

O editor da página guarda o recuo do verso (espaços largos U+2003) quando ela edita a questão.
Como a ficha deixou de repetir a questão, `auditar_habilidade.py` passou a comparar com o texto da própria questão (senão surgiam avisos falsos).
No ar desde 01/01 (versão `1798821369-a884`; para desfazer: `1798724429-5083`). Os 5 estão marcados como consertados; falta ela conferir.
Testado no navegador (Chromium, 1190 e 390 px, banco simulado): recuo aparece, editar o poema só muda o que foi digitado, sem erro de script.
Verificador: 585 pendências antes e depois; `comentarios.py`, os mesmos 10 erros. Não testado: a página real com a conta dela.

## Verificador
27/12: ver o commit do conserto visual (mesmo número antes e depois). Em 26/12, 586 pendências no fim. Antes, o último número anotado era 585 (`revisao-humana.md`), de antes de juntar o trabalho das outras sessões;
esta área não muda o banco nem as fichas.
