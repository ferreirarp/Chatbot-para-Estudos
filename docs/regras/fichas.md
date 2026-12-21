# Regras: fichas (áreas fichas e revisão; guia completo em `docs/comentarios_enem.md`)

- Fichas nunca trazem o nível de dificuldade nem as palavras "Fácil", "Mediana", "Difícil" ou "dificuldade" (nem no
  sentido comum), mesmo que `ver.py` mostre o nível.
- Chaves sempre em texto (`"1"`, `"91-ingles"`), iguais em `registrar()` e `recs()`: chave numérica deixa os recursos
  vazios sem erro no verificador.
- Fonte com letra diferente do gabarito oficial: fora dos recursos (ou com `sem_letra`), com nota ao professor; nunca
  dizer que concorda. Letra não vista no resumo da busca: `sem_letra=True`, e a ficha diz que a resposta foi refeita
  por dois caminhos.
- Classificação: disciplina dona do conteúdo e nome completo do tópico de `data/enem/taxonomia.json`; artes visuais
  e música são "Artes", não "Língua Portuguesa".
- Distrator sem conta identificada: "Não identificamos a conta que leva a esse valor com os dados do enunciado."
- Fato de atualidade não conferido em busca: tirar ou trocar por fato seguro; nada de memória sem aviso.
- Não rodar inteiros os lotes antigos `scripts/fichas_enem/r20*_lote*.py`: desfazem correções gravadas no JSON.
