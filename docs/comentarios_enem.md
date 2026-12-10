# Comentários das questões do ENEM 2025/2026: procedimento por prova

Cada sessão cuida de **uma prova** (um arquivo `data/enem/comentarios/<prova>.json`).
Várias sessões trabalham ao mesmo tempo no mesmo branch; as regras abaixo evitam conflito.

## Regras que não mudam

1. **Nada inventado.** Toda URL citada (em `recursos`, `recp` ou `fontes`) precisa ter
   aparecido num resultado de busca ou numa página lida nesta sessão. Sem fonte, sem link.
2. **Texto original.** Os comentários são escritos a partir da pesquisa, nunca copiados
   de resoluções de terceiros; as resoluções entram como recurso, com `credito`.
3. **Gabarito oficial manda.** O gabarito vem do banco (`ver.py`). Se uma resolução
   discordar, siga o gabarito e registre a divergência na `analise`.
4. **Números do INEP** (habilidade, nível de dificuldade) só se `ver.py` mostrar. Percentual
   de acerto citado por site de resolução vai com atribuição ("segundo dados divulgados por X").
5. **Questão anulada** (`ver.py` mostra ANULADA, em geral sem gabarito): faça a ficha
   mesmo assim, dizendo na `analise` que foi anulada e citando só o motivo que uma fonte
   publicou (não invente). Se houver resposta "pretendida", apresente-a como indicação
   das resoluções, nunca como gabarito. Sem gabarito e sem anulação: não faça a ficha e relate.

## Lições da revisão de 2025/2026 (valem para os próximos lotes)

A revisão das 1023 primeiras fichas achou erros só nos textos dos **distratores** e numa
`analise` de professor; as resoluções da letra certa estavam corretas. Por isso:

6. **Distrator com número:** antes de escrever "esse valor sai do erro X", refaça a conta
   em Python (`python3 -c ...`) e confira que dá o valor da alternativa. Se nenhum erro
   comum produzir o valor, diga isso com honestidade e mostre por que o valor é incompatível
   (ordem de grandeza, sinal, unidade). **Proibido** escrever "não corresponde às contas"
   sem mais nada, e proibido afirmar uma origem não conferida.
7. **Armadilha principal:** ao dizer na `analise` o que acontece se o aluno cometer o erro
   mais provável, calcule o resultado desse erro e veja em qual alternativa cai (foi aí que
   saiu a afirmação falsa da Q124 de 2025).
8. **Sem resolução publicada:** se nenhuma fonte trouxer a questão, resolva duas vezes por
   caminhos diferentes antes de gravar e registre isso na `analise`.
9. **Alternativas desalinhadas no banco** (texto de uma alternativa misturado com outra,
   ou cortado): não corrija os dados da prova; faça a ficha pelo PDF/imagem e relate o ID
   no relatório final.

## Regra nova (10/12/2026): habilidade do INEP ligada à explicação

10. **Argumento da habilidade.** Quando o banco trouxer a habilidade do INEP da questão
    (`ver.py` mostra "H<n>"; o texto de cada habilidade e da competência está em
    `data/enem/matriz_referencia.json`, por área), o feedback precisa ter **pelo menos um
    argumento que ligue essa habilidade à explicação**: dizer qual passo da resolução
    exercita o que a habilidade descreve, com as palavras da questão.
    - Exemplo (MT, H21 "resolver situação-problema cuja modelagem envolva conhecimentos
      algébricos"): "A H21 pede modelar uma situação com álgebra; aqui o passo decisivo é
      transformar 'o dobro do que sobrou' na equação 2(x − 30) = x."
    - **Onde:** obrigatório na `analise` do professor. No texto do estudante (resolução da
      letra certa ou `dica`), uma frase simples, sem o código, quando couber.
    - Não basta citar o código ("H21") nem copiar o texto da habilidade: o argumento tem
      de apontar o que, nesta questão, corresponde à habilidade.
    - **Sem habilidade do INEP** (ex.: 2016 3ª aplicação, questões sem microdados): a regra
      não se aplica. Não atribua ao INEP uma habilidade que ele não informou (regra 4).
    - Vale para as fichas novas e para a revisão das fichas já feitas.

## Passo a passo de um lote (10 questões)

```bash
python3 scripts/fichas_enem/ver.py 2025-belem-D1-CD1 1 10   # enunciado, gabarito, INEP, figuras
```

- Figuras: os caminhos impressos apontam para `data/enem/<ano>/img/...`; abra com o Read
  quando a questão depender da imagem.
- Pesquisa: uma busca Firecrawl por questão costuma trazer 4-6 resoluções
  (ex.: `"ENEM 2025" "questão 12" caderno azul <palavra-chave do enunciado>`), mais uma
  busca de leitura de apoio (Wikipédia em português) quando não houver chave pronta em
  `scripts/fichas_banco200/recursos.py`. Meta: ~3-4 créditos por questão; não raspe páginas
  inteiras se os trechos da busca bastarem.
- Escreva `scripts/fichas_enem/<prova>_loteNN_QXXX_YYY.py` seguindo o modelo
  `scripts/fichas_enem/r2025_D2_lote01_Q091_100.py` (funções em `scripts/fichas_enem/base.py`):
  `novo()` registra URLs novas; `rec()` recurso do estudante (trecho: enunciado | correta |
  A-E | dica | analise); `recp()` recursos do professor; `cl()` classificação;
  `mc()` monta a ficha; `salvar("<prova>", F)` grava.
- Chaves: número da questão como texto (`"12"`); nas questões de língua estrangeira do
  1º dia, `"1-ingles"`, `"1-espanhol"` etc. (uma ficha para cada versão).
- Classificação: `disciplina/conteudo/topico` exatamente como em `data/enem/taxonomia.json`
  (o validador recusa o que não bate); `subtopico` livre e específico.
- Tipos de recurso válidos: comentario | video | artigo | wikipedia | imagem | dados | apostila | simulador.

Depois de cada lote (o validador sai com código 1 se houver erro; não passe a saída
por `| tail` ou `| grep`, que escondem esse código e deixam o commit seguir):

```bash
python3 scripts/fichas_enem/<seu_script>.py
python3 scripts/comentarios.py && \
git add data/enem/comentarios/<prova>.json data/enem/comentarios/<prova>.js scripts/fichas_enem/<seu_script>.py
git commit -m "Fichas de comentário: <prova>, questões X a Y"
git pull --rebase origin claude/enem-question-extraction-e6x0c5 && git push origin HEAD:claude/enem-question-extraction-e6x0c5
```

## O que a sessão de prova NÃO faz

- Não commita `data/banco_questoes.js` nem arquivos de outra prova (`git add` só dos seus).
- Não publica a página (Artifact): a sessão coordenadora junta e publica.
- Não edita `base.py`, `ver.py`, `comentarios.py`, `taxonomia.json`, `questoes.html`
  nem `docs/plano.md`. Se precisar de mudança neles, descreva no relatório final.
- Não usa `git push --force` nem `git add -A`.

## Relatório final

Ao terminar (ou se travar), escreva em uma mensagem: questões feitas, questões puladas e
por quê, buscas/créditos gastos, divergências de gabarito e dúvidas de classificação.
