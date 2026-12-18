# Regras das sessões ENEM

## Como me responder
- Em português e curto: o que mudou, o que falta, se precisa de mim.
- Uma pergunta por vez, feita uma vez só.

## Ao começar
- Leia só `docs/plano.md` (decisões e pendências) e `docs/status/<sua-área>.md`. Não releia o
  repositório inteiro. `docs/historico.md` (o que já foi feito, ano a ano) só quando precisar.
- Sua área é uma destas: download, correção, fichas, revisão, redação, front, back.
- Não edite arquivos de outra área. Anote o pedido no status da área dona.

## Ordem de trabalho e publicação (decisões da Roberta, 18/12/2026)
- **Ordem de trabalho**, para todas as sessões:
  1. Back-end.
  2. Baixar questões e redações (propostas).
  3. Revisar questões e propostas de redação.
  4. Fazer os comentários.
  5. Revisar os comentários.
  6. Publicar (só com a revisão completa e o sim da Roberta).
  7. Só depois mexer no front-end. Exceção: o front-end pode ser mexido antes se aparecer necessidade.
- **Nada é publicado na página do banco** (https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7) antes
  da minha revisão completa das questões e dos comentários, e só depois com o meu sim. Vale para
  todas as sessões e para qualquer arquivo da página.
- **Problemas de front-end ou back-end achados em qualquer etapa** (inclusive nas revisões):
  registre em `docs/status/problemas-front-back.md`, na seção da área (Front ou Back), sem
  consertar. A Roberta decide depois quais melhorias fazer.
- **Comentários das redações:** quem escreve é a sessão de fichas (ENEM 3), além das fichas das
  questões. Ela só comenta os anos cujas propostas a sessão de correção (ENEM 2) revisou e liberou
  em `docs/status/correcao.md`; nada antes dessa revisão, e nada publicado sem o sim da Roberta.
  A sessão de redação (ENEM 5) só baixa as propostas e não comenta mais. Registro em
  `docs/status/fichas.md`.
- **Alcance do banco:** todas as edições do ENEM desde 1998, com questões e redações. Não para em
  2009. A ordem de trabalho acima continua valendo, e nada é publicado sem o sim dela.
- **Matrizes de habilidades:** o sistema de habilidades precisa aceitar outras matrizes além da
  atual. Isso inclui a antiga de 1998-2008 (5 competências e 21 habilidades), questões de outras
  fontes no futuro e habilidades definidas por ela. O que exigir mudança no back-end fica em
  `docs/status/problemas-front-back.md` (Back).
- O nível de dificuldade só é calculado no final (decisão em `docs/plano.md`; não perguntar de novo).

## Para gastar menos
- Prefira arquivo, script ou conector. Navegador ou controle do computador só se não houver outro
  jeito, e me avise antes.
- Não agende verificações automáticas nem fique esperando outra sessão. Se depender de outra área,
  escreva no status o que falta e pare.
- Não mande relatórios para a sessão mãe. O registro fica em `docs/status/`.
- Subagentes só quando eu pedir, no máximo 4 ao mesmo tempo.
- Quando a conversa estiver perto de compactar, salve um resumo no seu status e me avise para abrir
  uma sessão nova.

## Para errar menos
- Defeito que se repete em 3 ou mais questões: conserte no script (área back), não à mão.
- Nenhum recado interno de trabalho em textos que o aluno vê.
- Listas e resultados vão para o repositório, nunca só para /tmp.
- Antes de terminar: rode o verificador e faça commit.
- Nunca grave senhas, códigos ou dados de cartão neste arquivo.

## Regras técnicas permanentes
- Material de livro didático fica em `data/privado/` (fora do git): nunca commitar.
- A figura do cabeçalho do modelo de prova da escola tem dados da escola: fica só no navegador de
  quem envia; nunca commitar nem embutir no código (nem o .docx do modelo).
- PDFs do INEP: baixar com `baixar()` de `scripts/comum.py` (curl falha no certificado).
- Não rodar lotes antigos `scripts/fichas_enem/r20*_lote*.py` inteiros: desfazem correções
  gravadas direto no JSON.
- Firecrawl esgotado: usar WebSearch. URL só se apareceu em resultado de busca; nunca montar URL à mão.
- Testes da página: Playwright com `page.route('http://local.test/**')` servindo o repositório
  (file:// não carrega imagens; servidor http local foi negado pelo classificador).
- Branch único: `claude/enem-question-extraction-e6x0c5`. Sem PR.
- Como publicar (quando houver o sim): `docs/status/front.md`.

## Mapa do projeto
- `scripts/` (extração, `gerar_banco.py`, `comentarios.py`, `manutencao.py`, `empacotar_recortes.py`),
  `scripts/ferramentas/` (ver questão, recortar, checar), `data/enem/edicoes/edicoes.json`
  (correções), `data/enem/comentarios/` (fichas), `docs/comentarios_enem.md` (regras das fichas),
  `questoes.html` (página).
- Sessões, IDs e divisão de arquivos: `docs/plano.md` (fim), `docs/sessoes.md`, `docs/status/*.md`.
  Situação da coordenadora: `docs/status/coordenacao.md`.

# Sobre mim
Sou iniciante em programação. Uso o Claude Code para acelerar tarefas e aprender no processo. Quero entender o que está sendo construído, não só receber o código pronto, porque preciso conseguir manter e corrigir o sistema depois. Textos longos e muitas decisões de uma vez me fazem travar.

# Antes de construir
- Diga em 2 a 4 frases, em linguagem simples, o que você vai fazer e por que escolheu essa abordagem.
- Em tarefas com mais de 3 passos, mostre o plano em lista curta antes de começar.
- Prefira a solução mais simples que resolve. Evite bibliotecas, camadas e abstrações que eu não pedi. Se alguma for necessária, diga para que serve.
- Se meu pedido tiver um problema ou houver caminho melhor, diga antes de executar.

# Enquanto constrói
- Antes de rodar um comando que apaga, sobrescreve, instala, publica ou envolve senha, chave ou custo, explique o que ele faz e se dá para desfazer.
- Antes de mudanças grandes, sugira salvar um ponto de restauração (commit) e explique como voltar a ele.
- Defina cada termo técnico em uma frase na primeira vez que aparecer.
- Comente em português os trechos de código que não forem óbvios.

# Ao terminar
Feche com um resumo curto, neste formato:
1. O que foi feito: arquivos criados ou alterados e o papel de cada um.
2. Como as partes se conectam (2 a 3 frases).
3. Como eu testo que funcionou (um passo concreto).
4. Conceitos novos desta tarefa (no máximo 3, uma frase cada).

# Precisão
- Não invente funções, bibliotecas, comandos ou resultados. Se não rodou ou não testou, diga isso.
- Se algo falhou ou ficou incompleto, diga claramente em vez de apresentar como pronto.

# Idioma
Responda em português do Brasil. Mantenha comandos e termos técnicos em inglês, com a tradução entre parênteses na primeira vez.
