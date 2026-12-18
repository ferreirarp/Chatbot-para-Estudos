## Regras
- Responda em português, curto: o que mudou, o que falta, se precisa de mim.
- Uma pergunta por vez, feita uma vez só.
- Prefira arquivo, script ou conector. Navegador ou controle do computador só se não houver outro jeito, e me avise antes.
- Não agende verificações automáticas nem fique esperando.
- Subagentes só quando eu pedir.
- Nunca grave senhas, códigos ou dados de cartão neste arquivo.
- **Nada é publicado na página do banco** (https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7) antes da minha revisão completa das questões e dos comentários, e só depois com o meu sim. Vale para todas as sessões e para qualquer arquivo da página (regra de 18/12/2026).
- **Ordem de trabalho do ENEM** (definida pela Roberta, 18/12/2026), para todas as sessões:
  1. Back-end.
  2. Baixar questões e redações (propostas).
  3. Revisar questões e propostas de redação.
  4. Fazer os comentários.
  5. Revisar os comentários.
  6. Publicar (só com a revisão completa e o sim da Roberta).
  7. Só depois mexer no front-end. Exceção: o front-end pode ser mexido antes se aparecer necessidade.
- **Problemas de front-end ou back-end achados em qualquer etapa** (inclusive nas revisões): registre em `docs/status/problemas-front-back.md`, na seção da área (Front ou Back), sem consertar. A Roberta decide depois quais melhorias fazer.
- **Comentários das redações** (decisão de 18/12/2026), para todas as sessões: quem escreve é a
  sessão de fichas (ENEM 3), além das fichas das questões. Ela só comenta os anos cujas propostas a
  sessão de correção (ENEM 2) revisou e liberou em `docs/status/correcao.md`; nada antes dessa
  revisão, e nada publicado sem o sim da Roberta. A sessão de redação (ENEM 5) só baixa as propostas
  e não comenta mais. Registro em `docs/status/fichas.md`.
- **Alcance do banco** (decisão da Roberta, 18/12/2026), para todas as sessões: o banco inclui
  todas as edições do ENEM desde 1998, com questões e redações. Não para em 2009. A ordem de
  trabalho acima continua valendo, e nada é publicado sem o sim dela.
- **Matrizes de habilidades** (decisão da Roberta, 18/12/2026), para todas as sessões: o sistema de
  habilidades precisa aceitar outras matrizes além da atual. Isso inclui a antiga de 1998-2008
  (5 competências e 21 habilidades), questões de outras fontes no futuro e habilidades definidas
  por ela. O que exigir mudança no back-end fica em `docs/status/problemas-front-back.md` (Back).

## Situação desta tarefa (sessão coordenadora, 14/12/2026)
- **Objetivo:** banco de questões do ENEM (todas as provas, regular + reaplicação, 2026 para trás), com metadados do INEP, fichas de comentário (aluno e professor) e página publicada em https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7. Branch único: `claude/enem-question-extraction-e6x0c5`. Sem PR.
- **Feito:** 2016-2026 importados, corrigidos, com fichas, revisados e publicados (página v76). Regra 10 (habilidade do INEP argumentada na ficha) aplicada em 3899 fichas. 2011-2015 importados e corrigidos; banco regenerado com 2011-2026 (5935 questões), ainda sem fichas e sem publicar. Redação: 22 propostas com comentários (`data/redacao/`).
- **Falta:** fichas, revisão e publicação de 2011-2015; anos bloqueados no back (2014 3ª aplicação, 2011 2ª/PPL, 2010, 2009, escala CN 2011); leitura humana dos 22 comentários de redação (`revisado: false`); teste visual da página; links pendentes de fichas de 2016/2018/2019; nível de dificuldade só no final (decisão em docs/plano.md, seção 4 — não perguntar de novo).
- **Trabalho dividido em 7 sessões** (tag `enem-paralelo`); IDs, pendências e regras: `docs/plano.md` seção 6, `docs/sessoes.md`, `docs/status/*.md`. A dona lê os status; a coordenadora não repassa relatórios.
- **Arquivos importantes:** `scripts/` (extração, `gerar_banco.py`, `comentarios.py`, `manutencao.py`, `empacotar_recortes.py`), `scripts/ferramentas/` (ver questão, recortar, checar), `data/enem/edicoes/edicoes.json` (correções), `data/enem/comentarios/` (fichas), `docs/comentarios_enem.md` (regras das fichas), `questoes.html` (página).
- **Só nesta conversa até agora:**
  - Publicar: enviar só arquivos mudados; nunca passar `capabilities`; máximo 511 arquivos por versão; se recusar por "versão mais nova", comparar e publicar de novo.
  - Material de livro didático fica em `data/privado/` (fora do git): nunca commitar.
  - Firecrawl esgotado: usar WebSearch. URL só se apareceu em resultado de busca; nunca montar URL à mão.
  - PDFs do INEP: baixar com `baixar()` de `scripts/comum.py` (curl falha no certificado).
  - Não rodar lotes antigos `scripts/fichas_enem/r20*_lote*.py` inteiros: desfazem correções gravadas direto no JSON.
  - **Pendente, esperando a usuária:** importar as 4 recuperações novas feitas no chat do claude.ai "Estudo dirigido, prova e recuperação" (não consigo ler esse chat). Falta ela anexar os arquivos aqui ou publicar cada prova como documento. Gabaritos e rubricas já lidos em https://claude.ai/artifact/3GL9F8vYiCy6dBEUCECWm3: 1ª série 1º bim. (ciência, método, origem da vida), 1ª série 2º bim. (célula, organelas, sistema genital masculino), 1ª série 3º bim. (reprodução e embriologia; conferir se a prova é a "versão revisada, com contraceptivos e sistema nervoso"), 3ª série 3º bim. (populações e relações ecológicas). Usam o livro → `data/privado/` (como `data/privado/montar_2serie.py` e `montar_estudos.py`). Nunca importar só o gabarito sem o enunciado.
  - Junto, a redação "Nordeste joia rara: nosso legado tecnológico" (3ª série, recuperação da mostra cultural), no formato de `docs/redacao.md`, em área privada, com a rubrica do mesmo documento de gabaritos.
  - Modelo de prova da escola em `questoes.html` (commit ef8bcc8): a figura do cabeçalho tem dados da escola, fica só no navegador de quem envia; nunca commitar nem embutir no código (nem o .docx do modelo). Não testado no Word real nem dentro do claude.ai.
  - Testes da página: Playwright com `page.route('http://local.test/**')` servindo o repositório (file:// não carrega imagens; servidor http local foi negado pelo classificador).

# Regras para esta sessão (ENEM)

## Ao começar
- Leia só docs/plano.md e docs/status/<sua-area>.md. Não releia o repositório inteiro.
- Sua área: <download | correção | fichas | revisão | redação | front | back>.
- Não edite arquivos de outra área. Anote o pedido no status da área dona.

## Para gastar menos
- Não agende verificações automáticas nem fique esperando outra sessão. Se depender de outra área, escreva no status o que falta e pare.
- Não mande relatórios para a sessão mãe. O registro fica em docs/status/.
- Subagentes só quando eu pedir, no máximo 4 ao mesmo tempo.
- Prefira script, arquivo ou conector. Navegador ou controle do computador só se não houver outro jeito, e me avise antes.
- Quando a conversa estiver perto de compactar, salve um resumo no seu status e me avise para abrir uma sessão nova.

## Para errar menos
- Defeito que se repete em 3 ou mais questões: conserte no script (área back), não à mão.
- Nenhum recado interno de trabalho em textos que o aluno vê.
- Listas e resultados vão para o repositório, nunca só para /tmp.
- Antes de terminar: rode o verificador e faça commit.

## Como me responder
- Em português e curto: o que mudou, o que falta, se precisa de mim.
- Uma pergunta por vez, feita uma vez só.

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
