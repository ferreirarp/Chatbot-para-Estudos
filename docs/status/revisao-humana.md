# Situação: revisão humana (página da Roberta, antes de publicar)

Script: `scripts/revisao_humana.py`. Só lê o banco, as fichas, o auditor da habilidade e o verificador.

## Como usar (qualquer sessão)
1. `python3 scripts/revisao_humana.py gerar <prova>` (ex.: `2013_regular_D1_CD1`; a prova precisa estar no banco).
   Cria `.cache/revisao-humana/revisao_<prova>.html` (fora do git). Enviar o arquivo à Roberta no chat.
2. Ela abre no navegador, decide, clica em "Baixar decisões" e anexa `decisoes_<prova>.json` no chat.
3. `python3 scripts/revisao_humana.py guardar <arquivo>` junta em `docs/revisao-humana/<ano>.json`; commit e push.

## Como ler as decisões
`docs/revisao-humana/<ano>.json`: prova → id da questão → `decisao` ("aprovado", "problema" ou null = só nota),
`nota`, `motivos` (por que entrou na página) e `data`. Questão ausente = ainda não decidida.
Decisão registrada não libera publicação: continua valendo o sim da Roberta (CLAUDE.md).

## O que entra na página
Tudo o que o auditor da habilidade e o verificador apontam, e depois 5 sorteadas entre as demais. A ordem do sorteio é
fixa por prova; a amostra só muda se mudar a lista de apontadas.

## Situação (22/12/2026)
- Testada só com `2013_regular_D1_CD1` (Q9 e Q89 apontadas; Q46, 68, 65, 53 e 39 sorteadas). Nenhuma decisão real ainda.
- Não testado: prova com inglês/espanhol, texto-base compartilhado, 1998-2008 (o cabeçalho "QUESTÃO N" pode ser outro).
  O script avisa quando não acha a página do PDF.
- O verificador não cobre 1998 e 1999 (`manutencao.py` só lê pastas `20*`). O auditor só cobre fichas com habilidade.
- Não entram na página os apontamentos escritos à mão em `docs/status/revisao.md`.
- Verificador: 585 pendências antes e depois (nada do banco mudou).
