## Regras
- Responda em português, curto: o que mudou, o que falta, se precisa de mim.
- Uma pergunta por vez, feita uma vez só.
- Prefira arquivo, script ou conector. Navegador ou controle do computador só se não houver outro jeito, e me avise antes.
- Não agende verificações automáticas nem fique esperando.
- Subagentes só quando eu pedir.
- Nunca grave senhas, códigos ou dados de cartão neste arquivo.
- Não repasse os relatórios das outras sessões; eu leio em `docs/status/`. Só mencione outra sessão se o trabalho dela travar o seu (ex.: duas sessões no mesmo arquivo).

## Situação desta tarefa (sessão coordenadora, atualizado em 14/12/2026)

### Objetivo
Banco de questões do ENEM + questões autorais de Biologia, na página `questoes.html`, publicada em https://claude.ai/artifact/MYpQXjDMU9jRVsX3QY4oN7. Repositório público ferreirarp/Chatbot-para-Estudos; trabalhar, commitar e dar push só no branch `claude/enem-question-extraction-e6x0c5`. Não abrir PR sem pedido.

### Pendente (bloqueado, esperando a usuária)
- Importar as **4 recuperações novas** geradas no chat do claude.ai "Estudo dirigido, prova e recuperação" (não consigo ler esse chat). Falta: a usuária anexar os arquivos aqui ou publicar cada prova como documento (Claude Docs).
  - Gabaritos e rubricas já lidos em https://claude.ai/artifact/3GL9F8vYiCy6dBEUCECWm3 ("Gabaritos e rubricas – Recuperações (dez/2026)"): 1ª série 1º bim. (ciência, método, origem da vida); 1ª série 2º bim. (célula, organelas, sistema genital masculino); 1ª série 3º bim. (reprodução, embriologia; "versão revisada, com contraceptivos e sistema nervoso": conferir se a prova recebida é a revisada); 3ª série 3º bim. (populações e relações ecológicas). Cada uma: 10 questões (objetivas Q1,2,4,6,7,9 e abertas Q3,5,8,10). Fórmula das abertas: nota = (média LP/5)×0,4 + (média Bio/5)×0,6.
  - Decisões da usuária: usam o livro didático → vão para `data/privado/` (fora do git), como as da 2ª série (ver `data/privado/montar_2serie.py`, `montar_estudos.py`, `data/privado/proprias/*.json`).
  - Incluir também a **redação "Nordeste joia rara: nosso legado tecnológico"** (3ª série, recuperação da mostra cultural), no mesmo formato das redações do ENEM (`docs/redacao.md`, `data/redacao/`), em área privada, com a rubrica das 5 competências que está no documento de gabaritos.
- Nunca importar só o gabarito sem o enunciado.

### Feito nesta conversa (recente)
- Modelo de prova da escola em `questoes.html` (commit ef8bcc8, publicado v66): figura do cabeçalho enviada pela página e guardada só no navegador (tem dados da escola; nunca commitar nem embutir no código), campos "Tipo de avaliação", "Série e turma" e "Orientações" (texto antes de ":" em negrito, `__x__` sublinhado), A4 com margens do modelo (top 283, right 293, bottom 567, left 425 twips), Arial 9, 2 colunas com linha, "QUESTÃO n –", alternativas "A)". Não testado no Word real nem dentro do claude.ai; Century Gothic depende da fonte instalada. O modelo .docx enviado (`/root/.claude/uploads/.../Prova_Bimestral_Biologia_1serie.docx`) não vai para o git (conteúdo do livro).
- Perfis estudante / professor / administrador; botão "Baixar prova" sem impressão automática.
- Propostas de redação do ENEM 2016–2026: dados prontos em `data/redacao/` (feitos por outra sessão); a página ainda não mostra (cabe à sessão front).

### Como o projeto se organiza
- Várias sessões filhas trabalham em paralelo; cada uma registra em `docs/status/<sessão>.md` (back, front, download, correcao, fichas, revisao, redacao). Plano geral: `docs/plano.md`.
- Banco: `data/banco_questoes.js` (gerado por `scripts/gerar_banco.py`); correções manuais em `data/enem/edicoes/edicoes.json`; fichas de comentário em `data/enem/comentarios/` (validar com `python3 scripts/comentarios.py`, não usar pipe); pacotes de imagem por `scripts/empacotar_recortes.py` (fora do git, mas publicados).
- Publicar: Artifact com `file_path` = `questoes.html` e a URL acima; nunca passar `capabilities` (a página já tem as dela). Se a publicação for recusada por versão mais nova, comparar com a versão viva antes de republicar.
- Material do livro didático fica em `data/privado/` (gitignored). Não commitar dados pessoais ou de saúde (repositório público).
- Testes da página: Playwright com `page.route('http://local.test/**')` servindo o repositório (file:// não carrega as imagens; servidor http local foi negado pelo classificador de permissões).

# Sobre mim
Sou iniciante em programação. Uso o Claude Code para acelerar tarefas e aprender no processo. Quero entender o que está sendo construído, não só receber o código pronto, porque preciso conseguir manter e corrigir o sistema depois. Textos longos e muitas decisões de uma vez me fazem travar.

# Antes de construir
- Diga em 2 a 4 frases, em linguagem simples, o que você vai fazer e por que escolheu essa abordagem.
- Em tarefas com mais de 3 passos, mostre o plano em lista curta antes de começar.
- Prefira a solução mais simples que resolve. Evite bibliotecas, camadas e abstrações que eu não pedi. Se alguma for necessária, diga para que serve.
- Se meu pedido tiver um problema ou houver caminho melhor, diga antes de executar.

# Enquanto constrói
- Antes de rodar um comando que apaga, sobrescreve, instala, publica ou envolve senha, chave ou custo, explique o que ele faz e se dá para desfazer.
- Antes de mudanças grandes, sugira salvar um ponto de restauração (commit) e explique como voltar a ele.
- Defina cada termo técnico em uma frase na primeira vez que aparecer.
- Comente em português os trechos de código que não forem óbvios.

# Ao terminar
Feche com um resumo curto, neste formato:
1. O que foi feito: arquivos criados ou alterados e o papel de cada um.
2. Como as partes se conectam (2 a 3 frases).
3. Como eu testo que funcionou (um passo concreto).
4. Conceitos novos desta tarefa (no máximo 3, uma frase cada).

# Precisão
- Não invente funções, bibliotecas, comandos ou resultados. Se não rodou ou não testou, diga isso.
- Se algo falhou ou ficou incompleto, diga claramente em vez de apresentar como pronto.

# Idioma
Responda em português do Brasil. Mantenha comandos e termos técnicos em inglês, com a tradução entre parênteses na primeira vez.
