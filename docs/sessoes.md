# Sessões em paralelo (a partir de 10/12/2026)

Sete sessões trabalham ao mesmo tempo no **mesmo branch**
`claude/enem-question-extraction-e6x0c5`. Este arquivo diz quem é dono de quê e como uma
passa o trabalho para a outra. Leia inteiro antes de começar.

## Regras comuns (todas as sessões)

- **Git.** Antes de começar e antes de cada push: `git pull --rebase origin
  claude/enem-question-extraction-e6x0c5`. `git add` só dos arquivos da sua área (nunca
  `-A`). Nunca `--force`. Não crie PR. Mensagens de commit em português, terminando com as
  linhas de coautoria da sessão.
- **Arquivo gerado em conflito** (`data/banco_questoes.js`, `data/enem/comentarios/*.js`,
  `data/enem/relatorios/manutencao.json`): não faça merge à mão. Fique com a versão remota
  (`git checkout --theirs`, ou refaça o pull) e rode de novo o script que o gera.
- **Nada inventado.** Sem fonte vista nesta sessão, sem link, sem fato, sem número.
  Regras das fichas: `docs/comentarios_enem.md` (inclui a **regra 10**, habilidade do INEP).
- **Material de livro didático** fica em `data/privado/` e **nunca** vai para o git.
- **Firecrawl esgotado:** use WebSearch. Cada sessão tem um limite de ~200 buscas por rodada.
- **PDFs do INEP** ficam em `.cache/enem/<ano>/` (fora do git): cada sessão baixa o que
  precisar. `curl` falha no certificado do INEP; use `baixar()` de `scripts/comum.py`. Até
  2019 os nomes no site não seguem o padrão: a página
  `https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos/<ano>`
  lista os links; renomeie para o padrão do extrator (`<ano>_PV_impresso_D1_CD1.pdf`,
  `<ano>_GB_...`, `<ano>_PV_reaplicacao_PPL_D1_CD<n>.pdf`). Veja `docs/historico.md`, seção 4,
  para o que foi feito em cada ano.
- **Ferramentas:** `scripts/ferramentas/` (ver_questao.py, recortar.py, alts2.py,
  checar.py, banco.py) e `scripts/fichas_enem/ver.py`.
- **Situação de cada sessão:** cada uma mantém só o seu arquivo em `docs/status/`
  (`download.md`, `correcao.md`, `fichas.md`, `revisao.md`, `redacao.md`, `front.md`,
  `back.md`). É por ele que as outras sabem o que está pronto. Formato: uma linha por item,
  com data, ano/prova e estado ("pronto para correção", "corrigido", "fichas prontas",
  "revisado e publicado"...).
- **Página publicada:** `https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7` (arquivo
  `questoes.html`). **Nunca passe `capabilities`** ao publicar. Antes de publicar, faça pull.
  Se a publicação for recusada por versão mais nova, leia o aviso, confira que não perde
  nada e publique de novo. A página aceita no máximo 511 arquivos.

## Quem faz o quê

| Sessão | Faz | É dona de (só ela edita) |
|---|---|---|
| 1. Download | Baixa e importa os anos que faltam, em ordem decrescente (2015, 2014, ...): PDFs, perfil de página, extração, estruturação, detectores, microdados. | `data/enem/<ano>/` (anos novos), `data/enem/oficial/`, `.cache/` |
| 2. Correção | Corrige os dados de cada ano importado (comparação visual com o PDF), junta em `edicoes.json` e regenera o banco. | `data/enem/edicoes/edicoes.json`, imagens `*_ed.png` |
| 3. Fichas | Escreve as fichas dos anos corrigidos e completa os links de resolução que faltam (2016 primeiro). Segue a regra 10. | `scripts/fichas_enem/r<ano>*.py`, `data/enem/comentarios/<ano>_*` dos anos que estiver escrevendo |
| 4. Revisão | Revisa o resultado final (questão + metadados + ficha), aplica a regra 10 às fichas já existentes (2016-2026 e o banco de 200), roda o fechamento (`comentarios.py`, `manutencao.py`, `gerar_banco.py`, `empacotar_recortes.py`) e **publica os dados** (só depois da revisão completa e com o sim da Roberta; ver `CLAUDE.md`). | fichas já revisadas (depois que a sessão 3 entrega), `docs/historico.md` seção 4 (o feito) e `docs/plano.md` (pendências) |
| 5. Redação | Trabalha só nas redações (propostas, textos motivadores, competências, comentários). | `data/redacao/`, `scripts/redacao/`, `docs/redacao.md` |
| 6. Front | A página `questoes.html` (interface, exportações, perfis, testes visuais) e a **publicação da página**. Implementa na página o que a sessão de redação especificar. | `questoes.html`, `index.html` |
| 7. Back | Os scripts do pipeline (extrator, estruturador, importador, geração do banco, validadores) e os defeitos recorrentes do código. | `scripts/*.py` (exceto `fichas_enem/` e `redacao/`), `scripts/ferramentas/` |

### Passagem de trabalho

Download (status "pronto para correção") → Correção ("corrigido"; banco regenerado) →
Fichas ("fichas prontas") → Revisão ("revisado e publicado").

- **Download → Back.** A sessão de download que precisar mudar o código do extrator
  (perfil novo, regra de ano) pode fazer a mudança mínima. Antes, confira nos 4 anos mais
  próximos que nada muda. Depois registre em `docs/status/download.md`, para o back saber.
- **Back.** Toda mudança no extrator ou no estruturador é conferida antes/depois em todos
  os anos já importados. Nenhuma questão pode piorar (método em `docs/plano.md`, "defeitos
  recorrentes corrigidos no código").

### Quem regenera o banco

Correção (depois de juntar as edições de um ano) e Revisão (no fechamento). Ninguém mais.
