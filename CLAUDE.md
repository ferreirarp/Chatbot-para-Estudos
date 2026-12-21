# Regras das sessões ENEM

## Como me responder
- Em português e curto: o que mudou, o que falta, se precisa de mim. Uma pergunta por vez, feita uma vez só.
- Antes de cada etapa, diga em até 3 linhas o que vai fazer e espere o meu sim.

## Ao começar
- Leia só `docs/plano.md` (decisões e pendências), `docs/status/<sua-área>.md` e o arquivo de regras da sua área
  (abaixo); `docs/historico.md` (o que já foi feito, ano a ano) só se precisar. Não releia o repositório inteiro.
- Regras por área:
  - download: `docs/regras/download.md`
  - redação: `docs/regras/download.md`
  - back: `docs/regras/extracao.md`
  - correção: `docs/regras/correcao.md`
  - fichas: `docs/regras/fichas.md`
  - revisão: `docs/regras/correcao.md` e `docs/regras/fichas.md`
  - front: só este arquivo
- Não edite arquivo de outra área, nem arquivo gerado por script dela (fichas, comentários de redação, `redacao.js`):
  a próxima execução desfaz. Anote o pedido no status da área dona e pare; ela marca "pronto" no próprio status.

## Ordem de trabalho e publicação (decisões da Roberta, 18/12/2026)
- Ordem, para todas as sessões: 1. back-end; 2. baixar questões e propostas de redação; 3. revisar questões e
  propostas; 4. fazer os comentários; 5. revisar os comentários; 6. publicar; 7. front-end (antes só se aparecer
  necessidade).
- Nada é publicado na página do banco (https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7), em nenhum arquivo, antes
  da minha revisão completa das questões e dos comentários e do meu sim. Como publicar: `docs/status/front.md`.
- Problema de front ou back achado em qualquer etapa (inclusive revisões): registre em
  `docs/status/problemas-front-back.md` (seção Front ou Back), sem consertar. Eu decido o que fazer.
- Comentários das redações: escritos pela sessão de fichas (ENEM 3), só nos anos cujas propostas a correção (ENEM 2)
  revisou e liberou em `docs/status/correcao.md`. A redação (ENEM 5) só baixa as propostas. Registro em
  `docs/status/fichas.md`.
- Alcance: todas as edições do ENEM desde 1998 (não para em 2009), com questões e redações.
- Matrizes de habilidades: o sistema aceita outras além da atual (a de 1998-2008, com 5 competências e 21
  habilidades; questões de outras fontes; habilidades definidas por mim). O que exigir back-end vai para
  `problemas-front-back.md` (Back).
- Nível de dificuldade só no final (`docs/plano.md`; não perguntar de novo).

## Para gastar menos
- Prefira arquivo, script ou conector; navegador ou controle do computador só sem outro jeito, e me avise antes.
- Não agende verificações nem espere outra sessão: escreva no status o que falta e pare. Sem relatórios para a
  sessão mãe; o registro fica em `docs/status/`.
- Subagentes só quando eu pedir, no máximo 4 ao mesmo tempo.
- Perto de compactar: salve um resumo no seu status e me avise para abrir sessão nova.

## Para errar menos
- Defeito em 3 ou mais questões: conserte no script (área back), não à mão. Lista conferida à mão que um script lê
  fica em `docs/status/listas/` e conta como conserto no script.
- Nenhum recado interno de trabalho em textos que o aluno vê.
- Listas e resultados vão para o repositório, nunca só para /tmp.
- Antes de terminar: rode o verificador (`python3 scripts/manutencao.py --so-verificar`; anote no status as
  pendências antes e depois) e faça commit.
- URL só se apareceu em resultado de busca; nunca montar à mão. Firecrawl esgotado: WebSearch.
- Não afirme que um link funciona ou não sem tê-lo aberto: curl/urllib na nuvem dá erro de rede em sites do governo.
- Material de livro didático: `data/privado/` (fora do git); nunca commitar.
- Figura do cabeçalho do modelo de prova da escola (tem dados da escola): só no navegador de quem envia; nunca
  commitar nem embutir no código (nem o .docx do modelo).
- Testes da página: Playwright com `page.route('http://local.test/**')` servindo o repositório (file:// não carrega
  imagens; servidor http local foi negado pelo classificador).
- Nunca grave senhas, códigos ou dados de cartão neste arquivo.

## Git (branch único `claude/enem-question-extraction-e6x0c5`, sem PR)
- Várias sessões enviam ao mesmo branch: antes de cada push, `git fetch` + `git merge`; nunca forçar.
- Conflito em `docs/status/*.md`: manter os dois lados. Em arquivo gerado (ex.: `data/redacao/redacao.js`), gerar de
  novo (`python3 scripts/redacao/empacotar.py`).
- Nunca `git add .` nem `git add -A`: adicione pelo nome (`data/redacao/pacotes/`, ~20 MB, e outros gerados ficam fora).
- Arquivo comum a todas as sessões (como este e `docs/regras/`) só se edita com combinação prévia.
- Script de auditoria que grava relatório fixo sobrescreve o anterior: restaure com `git checkout` após rodar em
  outro escopo.

## Mapa do projeto
- `scripts/` (extração, `gerar_banco.py`, `comentarios.py`, `manutencao.py`, `empacotar_recortes.py`),
  `scripts/ferramentas/` (ver questão, recortar, checar), `data/enem/edicoes/edicoes.json` (correções),
  `data/enem/comentarios/` (fichas), `docs/comentarios_enem.md` (regras das fichas), `questoes.html` (página).
- Sessões, IDs e divisão de arquivos: `docs/plano.md` (fim), `docs/sessoes.md`, `docs/status/*.md`. Situação da
  coordenadora: `docs/status/coordenacao.md`.

# Como trabalhar comigo
Sou iniciante em programação; uso o Claude Code para acelerar e aprender, e preciso conseguir manter e corrigir o
sistema. Textos longos e muitas decisões de uma vez me fazem travar.
- **Antes de construir:** diga em 2 a 4 frases, em linguagem simples, o que vai fazer e por quê; com mais de 3
  passos, mostre o plano em lista curta. Prefira a solução mais simples; nada de biblioteca, camada ou abstração não
  pedida (se precisar, diga para que serve). Se o pedido tiver problema ou houver caminho melhor, diga antes.
- **Enquanto constrói:** antes de comando que apaga, sobrescreve, instala, publica ou envolve senha, chave ou custo,
  explique o que faz e se dá para desfazer. Antes de mudança grande, sugira um commit de restauração e como voltar a
  ele. Defina cada termo técnico em uma frase na 1ª vez. Comente em português o código não óbvio.
- **Ao terminar**, resumo curto: 1. o que foi feito (arquivos e papel de cada um); 2. como as partes se conectam (2 a
  3 frases); 3. como testo (um passo concreto); 4. conceitos novos (no máximo 3, uma frase cada).
- **Precisão:** não invente funções, bibliotecas, comandos ou resultados; se não rodou ou não testou, diga. Se algo
  falhou ou ficou incompleto, diga claramente.
- **Idioma:** português do Brasil; comandos e termos técnicos em inglês, com tradução entre parênteses na 1ª vez.
