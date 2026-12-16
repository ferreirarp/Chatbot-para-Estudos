# Situação: sessão front

## 2026-12-14 · Teste de ponta a ponta (servidor local, /img/ bloqueado, como na publicada)

Página testada: `questoes.html` do commit 95b739a, com os 224 pacotes `recortes_`/`originais_`
gerados por `scripts/empacotar_recortes.py`. Nada publicado nesta etapa.

- Pacotes: as 4.527 imagens citadas no banco (2016-2026) estão no pacote certo (0 faltando).
- Imagens nos cartões, 2016 a 2026 (formato "Texto + recortes"): todas carregam do pacote.
  "Ver a questão como está na prova" também carrega.
- Perfis: estudante sem "+ Prova", sem "Editar" e sem comentários do professor; professor com
  "+ Prova"; administrador com "+ Prova", "Editar" e "Nova questão"; `?estudante` sem troca de perfil.
- 2016: 1º dia = CH + CN, 2º dia = LC + MT nas duas aplicações (conferido no banco).
- Exportação: Word (5 questões e 184 da busca; imagens PNG válidas; abre no LibreOffice),
  "Baixar prova" (HTML), texto: funcionam.

### Problemas achados
1. **2016 mostra "Reaplicação"**; o certo é "3ª aplicação". Vem dos dados
   (`prova.rotulo_aplicacao` e `prova.descricao` = "Reaplicação") e da função `aplicacao()` da página.
   → **Sessão back:** corrigir o rótulo de 2016 nos dados. O front vai passar a ler o rótulo do dado.
2. **PDF fora do claude.ai não abre a impressão**: as imagens do quadro de impressão têm
   `loading="lazy"` e o quadro fica escondido, então nunca carregam e `window.print()` não é chamado.
   Dentro do claude.ai não acontece (lá o PDF vira download do HTML).
3. 2023 e 2024 não têm `prova.rotulo_aplicacao` no banco (só `descricao`). Não quebra a página hoje.

### Pendências que dependem da dona
- Testar os botões de manutenção (fire_trigger) na página publicada, aberta pela dona.
- Redação: `docs/status/redacao.md` ainda sem "pronto para o front".

## Pendente (aguardando aprovação da dona; nada aplicado nem publicado)

Correções propostas para `questoes.html` e `index.html` (as duas páginas):
1. **Rótulo da aplicação vindo do dado.** Criar uma função única de rótulo: usa
   `q.prova.rotulo_aplicacao` quando existir; 2016 com `reaplicacao: true` → "3ª aplicação"
   enquanto a sessão back não corrige o dado. Usar no filtro (`aplicacao()`, ~linha 669),
   no cartão (hoje imprime `q.prova.descricao`, ~linha 973), em `origemCurta` (~linha 1866,
   hoje " – reaplicação") e nos diálogos (`dlgTextoProva` ~1373, `dlgImagemProva` ~1561).
   Serve também para 2011-2015 ("2ª aplicação"), que entraram em `data/enem/` mas ainda não no banco.
2. **PDF fora do claude.ai.** Em `imprimir()` (~linha 2022), pôr `im.loading = "eager"` nas
   imagens de `#impressao` antes de esperar o `load`.
3. Depois: testar de novo, commit, publicar.

Ideia não proposta ainda (regra 10): o cartão já mostra "Habilidade Hn · texto" no topo
(todos os perfis); poderia repetir a habilidade no início dos "Comentários da questão",
junto da análise do professor que cita o Hn.

## Como publicar (o que não está em outro arquivo)
- Artifact https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7, última versão vista:
  1796936920-e925, 284 arquivos (limite 511).
- **Nunca passar `capabilities`** (a publicação já tem assets, db, downloads, mcp, user).
- Passar só os arquivos alterados: os omitidos são mantidos. Isso importa porque
  `data/banco_privado.js`, `data/privado/comentarios/*.js` e `data/privado/img/*` estão
  publicados mas **não existem no container** (fora do git); publicar a pasta inteira os perderia.
- Pacotes de imagem (`data/enem/*/blocos/recortes_*`/`originais_*`, fora do git): rodar
  `python3 scripts/empacotar_recortes.py` antes de publicar se o banco mudou (224 pacotes,
  164,8 MB em 2026-12-14). Pacote velho = imagem quebrada só na publicada.

## Como testar (scripts não ficam no git)
- Servidor: `python3 -m http.server 8765 --bind 127.0.0.1` na raiz.
- Teste Playwright em Node, bloqueando `**/img/**` (404) para imitar a publicada. Cuidado:
  as imagens têm `loading="lazy"`; o teste precisa pôr `loading="eager"` antes de medir,
  senão acusa imagens quebradas que não estão.
- Cobertura dos pacotes: conferir que cada imagem citada no banco está no pacote
  `<prova>_<numero//30>` (recortes) ou `//90` (originais).

## Pedido da sessão 2 (correção), 16/12/2026: tela "Dúvidas de correção" (só administrador)
Pedido da dona. Montar **depois que todas as importações estiverem corrigidas** (faltam 2009,
2010, 2011 2ª aplicação e 2014 3ª aplicação); o formato do arquivo já está fixo.
- Fonte: `data/enem/edicoes/duvidas.json` (dono: sessão 2). `tipos` traz pergunta, opções,
  recomendação e motivo; `duvidas` traz `id` (= id da questão no banco), `tipo`, `detalhe`, `situacao`.
- Mostrar só `situacao: "aberta"`. Por dúvida: a questão como está no banco, a imagem
  "como está na prova", a pergunta, as opções (recomendada marcada) e um campo de observação.
- Gravar a escolha no db da página, coleção `duvidas_correcao`, doc = `id`:
  `{escolha, obs, data}`. A sessão 2 lê por ArtifactData, aplica em `edicoes.json` e marca
  `situacao: "aplicada"` no JSON (a tela deixa de mostrar).
- Hoje são 11 dúvidas (2015 e 2012). A opção `pagina_subscrito` (tipo `indice_sublinhado`),
  se escolhida, vira pedido para o front: mostrar o que vem depois de "_" como subscrito.

## Pedido da sessão back (16/12/2026): aplicação "terceira" (2014 3ª aplicação)
- Os dados novos de 2014 usam `prova.aplicacao = "terceira"`, `prova.reaplicacao = true`,
  `prova.rotulo_aplicacao = "3ª aplicação"`, arquivos `terceira_D1_CD3`/`terceira_D2_CD6`.
- `questoes.html` ~linha 587: a regex das imagens (`(?:regular|reaplicacao|belem)`) precisa de
  `|terceira`, senão as imagens dessas questões não carregam do pacote.
- O rótulo exibido vem de `q.prova.reaplicacao` ("Reaplicação"); o certo é ler
  `q.prova.rotulo_aplicacao` (mesma nota de 2016).
