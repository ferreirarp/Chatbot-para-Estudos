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
