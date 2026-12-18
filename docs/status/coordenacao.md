# Situação: sessão coordenadora

Trechos que estavam no `CLAUDE.md` até 18/12/2026 (movidos sem mudança). São histórico e
pendências da coordenadora, não regras para todas as sessões. Parte pode estar desatualizada:
a situação de cada área está no status dela.

## Situação desta tarefa (texto de 14/12/2026) (sessão coordenadora, 14/12/2026)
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
