# Situação: interface de revisão (página online da Roberta)

**Link fixo (artifact privado, só a Roberta abre):** https://claude.ai/artifact/6cteaNDZwLWUJQUJTW3oz2
Slug: `2d808deb-11af-4c66-af54-6bdd2a8b4583`. No ar desde 26/12/2026: 2013 regular, D1 e D2 (185 questões).
É separada do Banco de Questões, que continua sem publicação até o sim dela.

## O que a página faz
- **Lote** (principal): 5, 10 ou 20 questões sorteadas, variando ano, área e tipo, sem repetir as já vistas. Cada uma ao lado da
  página do PDF. Ela escreve os problemas gerais e marca questões como exemplo.
- **Olhar a fundo**: as que ela separou, as com aviso automático ou a prova inteira. Aprovar, apontar problema, corrigir texto e
  comentário, marcar borda errada.
- Tudo fica guardado no banco de dados da própria página. Ela não baixa nem anexa nada.
- **Questão e página escaneada sempre juntas (pedido dela, 26/12):** lado a lado; até 860 px a prova já abre ampliada na coluna da questão e há os
  botões "As duas", "Questão" e "Prova"; até 560 px (celular), questão em cima e prova embaixo.
- **Fonte (pedido dela, 26/12):** Open Sans, com negrito e itálico verdadeiros, e referências maiores e na cor do texto. Só nesta página;
  `questoes.html` segue com Source Serif 4, carregada sem o itálico verdadeiro (o navegador inclina as letras) e com seminegrito.

## 1. Consertar os problemas que ela apontou (qualquer sessão que ela pedir)
1. `git pull`. Ferramenta `mcp__claude-artifacts__db_list` com o slug acima, `as_file: true`, `limit: 1000`, uma vez para a coleção
   `problemas` e outra para `decisoes`. Cada resposta diz onde salvou o arquivo (coleção vazia não gera arquivo).
2. `python3 scripts/revisao_humana.py receber <arquivo1> <arquivo2>`: mostra os problemas abertos com os exemplos, registra tudo em
   `docs/revisao-humana/` e já aplica as correções de texto que ela fez a fundo. Na saída:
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

## Verificador
586 pendências no fim. Antes, o último número anotado era 585 (`revisao-humana.md`), de antes de juntar o trabalho das outras sessões;
esta área não muda o banco nem as fichas.
