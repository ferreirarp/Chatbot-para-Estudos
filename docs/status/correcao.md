# Situação: sessão correcao


- 13/12/2026: defeitos conhecidos (plano, seção 5) corrigidos em `edicoes.json`; banco regenerado:
  - 2023 regular D2 Q129: figura do Aldrin cortada embaixo ("Cl Cl" e "Aldrin" caíam no texto); recortada de novo.
  - 2025 regular D2 Q107: texto de abertura dentro do recorte da figura; separado. A 4ª joaninha cortada nas alternativas vem assim do próprio PDF (não é defeito).
- 14/12/2026: 2015: corrigido; banco regenerado.
  - Revisadas: todas as 199 questões com figura/alternativa-imagem das 4 provas + amostra de texto (≥15 por prova) + comparação automática texto JSON × texto do PDF em todas.
  - 137 corrigidas em `edicoes.json` (regular D1 47, regular D2 32, 2ª aplicação D1 36, 2ª aplicação D2 22); 2015 entrou no banco com 370 questões, 0 "(cid:", todas com gabarito.
  - Banco gerado SEM 2011-2014 (ainda não corrigidos): rodei `gerar_banco.py` numa cópia sem essas pastas. Ver item para o back abaixo.
  - Não corrigido (vem do PDF): reaplicação D1 Q15 "representanção". Dúvidas deixadas: créditos de fonte dentro da figura (reg. D2 Q96 Q110; reap. D1 Q28 Q40); índices sem Unicode escritos com "_" (reg. D1 Q70 k_d, D_d/D_m; reap. D1 Q67 µ_c).
- Defeitos recorrentes de 2015 (para a sessão 7, back):
  1. Alternativa E vazia: quando a E fica no fim da coluna, antes do separador ◇◇◇ (ou de um pedaço vazio do topo da coluna seguinte), sai como imagem com texto "" (≈86 questões nas 4 provas). Às vezes traz o título da área seguinte (reg. D1 Q45, reg. D2 Q95-ingles, reap. D1 Q45, reap. D2 Q95-ingles).
  2. Fórmulas, frações curtas e linhas de texto com símbolo viram figura, às vezes cortadas ao meio (reg. D2 Q137 Q142 Q152 Q180; reap. D1 Q46 Q49 Q63 Q67 Q73 Q86; reap. D2 Q147 Q152 Q156 Q162 Q167 Q179; reg. D1 Q53 Q70).
  3. Figura perde a última linha/título/rótulo de eixo, que cai no texto (reg. D1 Q27 Q50; reg. D2 Q136 Q140 Q144 Q154 Q177; reap. D1 Q11 Q52 Q59 Q82 Q90; reap. D2 Q102 Q137 Q149 Q151).
  4. Esquemas partidos em várias figuras seguidas (reg. D1 Q68 Q88 Q90).
  5. Setas de equação química (⇌, →) somem; íons com carga antes do índice ("NO ⁻₃" em vez de "NO₃⁻") (reg. D1 Q46 Q55 Q71; reap. D1 Q51).
  6. `enunciado` perde expoentes que os blocos têm (reg. D2 Q141 Q146 Q174 Q175 Q178); hífen de fim de linha vira "- " (reg. D2 Q91-espanhol Q109).
  7. `gerar_banco.py` inclui todo ano que tem pasta em `data/enem/`, mesmo sem correção (2011-2014). Sugestão: só incluir anos marcados como corrigidos (ou uma lista de anos liberados).
