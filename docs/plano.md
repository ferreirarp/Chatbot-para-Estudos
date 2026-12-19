# Plano do banco de questões ENEM

Só decisões em vigor e pendências. O que já foi feito, com os detalhes técnicos de cada ano
(caminhos de download, perfis de página, correções, microdados), está em `docs/historico.md`.
A situação de cada sessão está em `docs/status/<área>.md`. Ao concluir algo, tire daqui e
acrescente o "feito" no histórico.

## Decisões em vigor

- **Regras gerais** (ordem de trabalho, publicação só com o sim da Roberta, alcance desde 1998,
  várias matrizes de habilidades, quem comenta as redações): no `CLAUDE.md`.
- **Nível de dificuldade é calculado no final** (decisão de 14/12/2026; não perguntar de novo).
  O nível é relativo à faixa de notas do banco: cada ano novo muda o nível de questões antigas.
  1) Ninguém recalcula nem corrige o nível das fichas até entrarem os anos que faltam.
     As outras partes das fichas seguem normalmente.
  2) Com o banco completo, `calibrar()` (`scripts/gerar_banco.py`) roda uma vez e os cortes das
     7 faixas são gravados num arquivo fixo do repositório. Daí em diante `nivel()` usa esses
     cortes fixos e não recalcula a régua, nem para anos novos.
  3) Só então o parágrafo de nível das fichas ("Dados do INEP") é gerado, uma vez.
- **Importar anos anteriores:** um ano de cada vez, descendo. Antes, verificar o leiaute dos
  cadernos e se os microdados trazem `ITENS_PROVA` no mesmo formato. Detectores que valem repetir
  em cada ano (detalhes em `docs/historico.md`, 2022): recorte com conteúdo encostado na borda;
  texto curto colado em figura; figuras consecutivas; linha de eixo ("0 2 4 6 ... Tempo (min)")
  no texto; alternativa com "palavra. palavra".
- **Regra 10** (habilidade do INEP argumentada na ficha): concluída. Não se aplica onde não há
  habilidade do INEP: 2016 reaplicação, 2026 e 2021 regular D2 Q138 (anulada).
- **Texto que vem errado do próprio PDF não é corrigido**: "UM/ESA" em 2023 reaplicação D1 Q64;
  "anemocoria" em 2024 reaplicação D2 Q131 (a ficha explica que é anemofilia).
- **Perfis da página:** quem só visualiza o link vê o perfil **estudante**; dono e editores veem
  o **professor** (botão "Ver como" alterna). Localmente abre como professor; `?estudante` força
  a visão do aluno.
  - Estudante: treino limpo (sem montagem de prova, edição ou manutenção), comentário direto e
    motivador, o erro do aluno primeiro, com leituras para revisar.
  - Professor: análise da questão, como trabalhar em sala, atualidades (com links), mais a visão
    do estudante recolhida.
  - **Administrador** (as mesmas pessoas do professor): só nele aparecem "Editar questão/imagem",
    "Edições" (+ Nova questão, baixar edições) e "Manutenção do banco". O professor fica só com
    comentários e montagem de prova.
  - Fichas: campo `dica` (estudante) e bloco `professor` (`analise`, `em_sala`, `atualidades`,
    `recursos`).
  - Limite: o conteúdo do professor vai no código da página; um aluno com conhecimento técnico
    consegue lê-lo. Não guardar ali nada sigiloso.
- **Questões autorais:** Banco ENEM Biologia (200, público); prova bimestral, recuperação e
  estudos dirigidos da 2ª série (83) ficam em `data/privado/` (fora do git), com fichas em
  `data/privado/comentarios/`. O Estudo dirigido 1 não tem gabarito no original: as respostas
  foram escritas a partir do livro e estão marcadas como tal.
- **Modelo de prova da escola:** formato padrão da prova (Word e página). A figura do cabeçalho
  tem dados da escola e fica só no navegador de quem envia (o repositório é público).

## Pendências

### Conteúdo (fichas, revisão, links)
- **Revisão humana das fichas:** estão `revisado: false`. Prioridade antiga: 2025 reaplicação
  2º dia (54 fichas sem resolução publicada para conferir) e 2025 Belém.
- **Banco de 200 e 2ª série:** fichas ainda sem revisão humana.
- **Links de resolução:** 2016 completos em 13/12; a 2019 reaplicação D1 Q87 segue sem resolução
  publicada encontrada. Situação atual em `docs/status/fichas.md`.
- **Taxonomia:** não há tópico para "sistemas lineares" nem "sensoriamento remoto" (as fichas
  usaram o mais próximo).
- **Matriz nova:** confirmar se há nova Matriz de Referência (Novo Ensino Médio) com vigência
  anunciada. Se houver, `scripts/taxonomia.py` precisa de uma versão nova.
- **2016 2ª aplicação** (dez., escolas ocupadas): opcional, não importada.

### Back (extrator e estruturador): defeitos recorrentes ainda não resolvidos
- Linhas de texto com fração, raiz, π ou índice viram figura (às vezes cortada).
- Índice e carga química na ordem errada ("PO ³⁻₄", "CO ²⁻₃").
- Texto escondido de fórmula química entra no texto (2020).
- Linhas em branco espúrias em poemas e listas; rótulos na borda da figura caem no texto.
- Circunflexo de ângulo vira seta (U+20D7).
- Título da área seguinte entra na última alternativa (2016 Q45, Q95-inglês).
- Defeitos pontuais: 2023 regular Q129; 2025 regular Q107 (texto dentro do recorte).
- Situação atual e pedidos novos: `docs/status/back.md` e `docs/status/problemas-front-back.md`.

### Exportação em documento (front)
- Modelos prontos (ex.: "simulado", "lista de exercícios"), se fizerem falta no uso.
- Alternativas em linha (quando curtas) e outra numeração das questões.
- No PDF pela janela de impressão, o número das páginas depende do navegador (Chrome e Edge
  recentes mostram; Firefox não).
- Avaliar PDF gerado direto, sem a janela de impressão. Exige uma biblioteca externa; hoje o
  container não alcança os servidores de bibliotecas, então não há como testar daqui.
- Modelo da escola: não testado no Word real nem dentro do claude.ai.

### Manutenção
- **Botões da página** ("Manutenção do banco"): testar de ponta a ponta. A dona abre a página
  publicada com o conector Claude Code Remote ativo e dispara.
- **Tarefas agendadas sem conectores:** a organização não permite gravar conectores nelas; as
  sessões disparadas usam a busca nativa (WebSearch), ainda não testada nesse contexto.

## Coordenação das sessões paralelas

Regras e divisão de arquivos: `docs/sessoes.md`. Situação de cada sessão: `docs/status/*.md`.
Situação da coordenadora: `docs/status/coordenacao.md`. Sessões criadas em 10/12/2026 (tag
`enem-paralelo`, todas no branch `claude/enem-question-extraction-e6x0c5`):

| Sessão | ID |
|---|---|
| 1 Download | session_01JkFeWmhFNFaK8uoRpDabAe |
| 2 Correção | session_01JkFeWoQsAyuBqRxRbH4MJd |
| 3 Fichas | session_01JkFeWnvmjHjgC9XDpYA2iF |
| 3b Fichas (desde 19/12, sucede a 3) | session_01JkFeWmsaU8UkMH6vDV4rc5 |
| 4 Revisão | session_01JkFeWpNSrMzqRTZfxkEWUn |
| 5 Redação | session_01JkFeWmDWk7kmWikdDaaS9J |
| 6 Front | session_01JkFeWnK7dfvS3MVhybQ9CS |
| 7 Back | session_01JkFeWjzHzMyiggjfN9NvtL |

A coordenadora não repassa relatórios das sessões; a dona lê `docs/status/`.
