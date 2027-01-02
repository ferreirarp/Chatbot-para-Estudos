# Situação: sessão front

## REGRA DA DONA (18/12/2026): nada vai para a página do banco antes da revisão completa
Nada é publicado na página do banco (https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7) antes de a
dona fazer a revisão completa das questões e dos comentários. Só publicar depois dessa revisão,
com o sim dela. A versão 77 (só `questoes.html`, 4 correções do front) foi publicada às
16:33 UTC com o sim dela, e a ordem de parar chegou às 16:34 UTC, depois da publicação.

## Para retomar depois do /clear (resumo de 18/12/2026)
- **Estado:** `questoes.html` com as 4 correções de 18/12 (rótulo da aplicação vindo do dado,
  PDF fora do claude.ai, troca de imagem em questões com blocos, imagens `terceira`), publicado
  na versão 77. Nada do front está pendente de commit. `index.html` é outra página (chatbot
  antigo), sem o banco: não precisa das correções do front.
- **Ordem de trabalho (CLAUDE.md):** o front fica para o fim, salvo necessidade. Nada vai para a
  página sem a revisão completa da dona e o sim dela.
- **Fila do front, quando chegar a vez:**
  1. Tela de redação (dados em `data/redacao/`, especificação em `docs/redacao.md`). Atenção:
     desde 18/12 os comentários das redações são escritos pela sessão de fichas e só depois da
     revisão da correção; a tela deve aceitar proposta sem comentário.
  2. Tela "Dúvidas de correção" (pedido da sessão 2, seção abaixo), depois das importações.
  3. Itens da seção Front de `docs/status/problemas-front-back.md` (hoje: redação 2008 com tema
     resumido por nós; a tela deve indicar isso). A dona decide quais entram.
  4. (19/12, da back) Habilidades com várias matrizes: o banco tem `habilidade.matriz` (hoje só
     "enem2009"). Quando entrar outra matriz, o filtro de habilidade, a área tirada de
     `chave.split(" ")[0]` e o editor (H1-H30) precisam separar por matriz. Nada quebra antes disso.
  5. (19/12, da correção; está na seção Back de `problemas-front-back.md` por engano) Tela
     "Dúvidas de correção": listar os tipos a partir de `tipos` do `duvidas.json`, não de lista
     fixa (entrou `gabarito_divergente`).
- **Remover quando a back corrigir o dado:** em `rotuloAplicacao()` (`questoes.html` ~linha 669),
  a exceção "2016 com reaplicação = 3ª aplicação". Conferir antes no banco gerado.
- **Ideias não pedidas (só se a dona quiser):** repetir a habilidade (Hn) no início dos
  "Comentários da questão"; miniatura da página na galeria (ela pode escolher no menu Compartilhar).
- **Depende da dona:** testar os botões de "Manutenção do banco" na página publicada (conector
  Claude Code Remote nunca testado de ponta a ponta).
- **Trabalho de coordenação feito nesta sessão em 18/12, a pedido da dona:** regras novas no
  `CLAUDE.md` (publicação, ordem de trabalho, registro de problemas); limpeza do `CLAUDE.md`
  (situação da coordenadora em `docs/status/coordenacao.md`); `docs/plano.md` só com decisões e
  pendências, histórico em `docs/historico.md`. Os status de fichas, revisão e back ainda citam
  "plano.md, seção 4": essa seção está igual em `docs/historico.md`.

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

## 2026-12-18 · 4 correções aplicadas em `questoes.html` (testadas; página atualizada, versão 77)
`index.html` é outra página (chatbot antigo), sem o banco: não precisa das correções.
1. **Rótulo da aplicação vindo do dado:** `rotuloAplicacao()` e `descricaoProva()` (~linha 669)
   usam `prova.rotulo_aplicacao`; 2016 com `reaplicacao: true` → "3ª aplicação" (exceção
   provisória até a back corrigir o dado); `aplicacao: "terceira"` → "3ª aplicação". Usado no
   filtro, no cartão, em `origemCurta` e nos diálogos de edição. O filtro passou a ter
   "3ª aplicação" (185 questões de 2016) separada de "Reaplicação".
2. **PDF fora do claude.ai:** `imprimir()` põe `loading = "eager"` nas imagens do quadro escondido.
3. **Troca da imagem "como está na prova" em questões com blocos** (igual ao `gerar_banco.py`):
   saiu o `!o.blocos`, e o "Ver a questão como está na prova" mostra a imagem trocada.
4. **Imagens da 3ª aplicação de 2014:** a regex de `pacoteDe()` aceita `terceira` (igual a
   `scripts/empacotar_recortes.py`). Só testada com nomes de arquivo: o banco ainda não tem 2014 3ª.

Teste (Playwright, repositório servido por `page.route`, `/img/` bloqueado): cartões de 2016
reaplicação mostram "ENEM 2016 · 3ª aplicação"; Imprimir fora de quadro chama `window.print`
com as 3 imagens carregadas; edição de imagem simulada em 2016-reaplicacao-D1-CD9-Q002 aparece
no cartão com o selo "Editada"; nenhum erro de JavaScript.

**Fila do front:** (1) tela de redação
(`docs/status/redacao.md` diz "pronto para o front" desde 14/12; especificação em
`docs/redacao.md`); (2) tela "Dúvidas de correção", depois das importações (seção abaixo).

## Como publicar (o que não está em outro arquivo)
- Artifact https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7, última versão: 77
  (1797611634-0b6a, 18/12/2026, só `questoes.html`), 284 arquivos (limite 511).
- Se a publicação for recusada por "não viu a versão ao vivo" e o diff mostrar só as suas
  mudanças, publique de novo o mesmo arquivo (na 2ª recusa, mais uma vez: a 3ª passa).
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

## Pedido da sessão back (16/12/2026): aplicação "terceira" (2014 3ª aplicação) · FEITO em 18/12 (versão 77)
- Os dados novos de 2014 usam `prova.aplicacao = "terceira"`, `prova.reaplicacao = true`,
  `prova.rotulo_aplicacao = "3ª aplicação"`, arquivos `terceira_D1_CD3`/`terceira_D2_CD6`.
- `questoes.html` ~linha 587: a regex das imagens (`(?:regular|reaplicacao|belem)`) precisa de
  `|terceira`, senão as imagens dessas questões não carregam do pacote.
- O rótulo exibido vem de `q.prova.reaplicacao` ("Reaplicação"); o certo é ler
  `q.prova.rotulo_aplicacao` (mesma nota de 2016).

## Pedido da correção (20/12/2026): índice escrito com "_" vira subscrito na página (decisão da Roberta)
- Dúvida `indice_sublinhado` decidida como `pagina_subscrito`: onde o texto guardado tiver `letra_índice` (ex.: "k_d", "D_d", "D_m", "µ_c"), a página deve mostrar o que vem depois do "_" como subscrito (k<sub>d</sub>). Casos hoje: 2015 regular D1 Q070 e 2015 2ª aplicação D1 Q067. Cuidado para não pegar URLs e nomes de arquivo com "_" (ex.: "ultimas_noticias.php"): sugestão, só converter quando o "_" vier entre uma letra/símbolo isolado e 1-2 letras, fora de URL.
- **Cuidado (correção, 22/12):** 2016 2ª apl. D2 Q121 (`2016-segunda-D2-CD7-Q121`) ensina netiqueta e traz "_sublinhar_" e "*grifar*" com os sinais literais; eles têm de continuar aparecendo como estão.
- Em `data/enem/edicoes/duvidas.json` essas duas estão com `situacao: "aguardando_front"`; ao terminar, anote aqui e a correção marca "aplicada".

## Mudança feita pela sessão back com autorização da Roberta (22/12/2026): sublinhado no texto das questões
- `questoes.html`: `fmt` troca `++trecho++` por `<u>trecho</u>` (constante `SUBLINHADO`; a marca tem de estar colada
  no trecho, sem espaço nem outro "+" dos lados, para não pegar "++"/"+++++" de verdade de 2006 Q036 e 2014 Q148).
  `indexar` (busca) e `textoCurto` tiram a marca. O Word já exportava `<u>`. Quem gera a marca: o extrator de
  1998-2008 (detalhes em `docs/status/back.md`). Testado com Playwright (2003 Q024); página publicada não mudou.

## Pedido da correção (22/12/2026): aviso na questão anulada que o Inep pontuou (decisão da Roberta)
- Questão: `2016-segunda-D1-CD2-Q052` (2016 2ª aplicação, CN). O caderno traz "Anulado" e o banco a grava com
  `anulada: true` e sem gabarito, mas **o Inep a contou na nota com gabarito A** (conferido pela back nos microdados;
  ver `back.md`, "Escala de notas").
- Hoje a página mostra "Anulada pelo INEP" e "Questão anulada: sem resposta oficial." Pedido: mostrar um aviso curto,
  por exemplo "Anulada no caderno; o Inep a contou na nota com gabarito A." O banco não muda.
- Hoje não há campo para isso (`observacao` aparece como "Por que esta classificação"); se precisar de campo novo no
  banco, combinar com a back. Pela ordem de trabalho, o front vem depois da publicação, salvo necessidade.
- Ao fazer: marcar "pronto" aqui.

## Pedido da Roberta (02/01/2027): barra de nível da explicação e opções de glossário
Palavras dela: "talvez até incluir uma barra de seleção de nível de detalhamento que o aluno poderia mover de acordo com a dificuldade"; sobre o
glossário, apontar o cursor ou tocar na palavra é o padrão, "mas anote para que depois o front dê opções de modelos de glossário ou mesmo sem
glossário nenhum". Fazer só na vez do front, depois que ela aprovar o modelo. Modelo em teste, com 10 questões de 2013:
https://claude.ai/artifact/Uwrxmk8Hz7uT5Q8qg2CznF (só ela abre). Nenhuma ficha mudou.
- **Barra de nível:** quatro posições (Dica, Resumo, Explicação, Passo a passo). "Explicação" é o comentário que já está na ficha, como está:
  decisão da Roberta, 02/01, "manter os comentários antigos como um nível de detalhamento intermediário". O nome do nível é sugestão nossa.
  A escolha do aluno vale para as questões seguintes.
- **Glossário, padrão:** palavra sublinhada; a definição aparece com o cursor ou com o toque, com a fonte.
- **Glossário, opções a oferecer ao aluno:** ela pediu opções de modelos e a de não ter nenhum. Ideias nossas para os modelos, a confirmar com ela:
  lista de palavras no fim da questão; só depois de responder.
- **Palavra que entrega a resposta:** antes de responder, mostrar só o sentido geral; o sentido naquela questão, depois. Vale para qualquer modelo.
- **Dados:** glossário central (um verbete, um ou mais sentidos, fonte) e, em cada questão, a palavra, o verbete e o número do sentido.
