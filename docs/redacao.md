# Redação do ENEM: dados e especificação para a página

Dona das propostas: sessão 5 (redação), que baixa e confere. Dona dos comentários: sessão 3 (fichas),
desde 18/12/2026; comenta cada ano depois que a sessão de correção revisa as propostas. Dona da página:
sessão 6 (front).
Este documento diz **o que a página mostra** e **onde está cada dado**.

## 1. O que existe

- 37 propostas de redação, 2007 a 2026 (de 2009 para trás, só a regular): regular e reaplicação de cada ano, mais "Belém" em 2025.
  Tema, instruções, textos motivadores e fontes vêm do PDF oficial do INEP, conferidos à mão
  contra a imagem da página (`conferido: true`).
- As 5 competências oficiais, a regra da nota e a definição de tangenciamento, copiadas da
  cartilha do participante do INEP de 2025 (fonte e link dentro do arquivo).
- Comentários por tema (para o estudante e para o professor): 24 prontos (2026 a 2015), todos com
  `revisado: false`. Os de 2014 para trás são escritos pela sessão de fichas, depois da revisão das
  propostas. Um tema sem comentário simplesmente não tem a seção.

## 2. Como a página carrega

```html
<script src="data/redacao/redacao.js"></script>   <!-- define window.REDACAO -->
```

`redacao.js` é gerado por `python3 scripts/redacao/empacotar.py` (não editar à mão).

**Imagens.** Cada caminho `data/redacao/img/<nome>.png` existe como arquivo no repositório.
Na página publicada (que não serve as PNGs soltas), use o pacote da proposta:
`data/redacao/pacotes/<id>.json` = `{ "<nome>.png": "data:image/png;base64,..." }`.
São 37 pacotes (um por proposta, ~20 MB no total). Eles **não vão para o git**: rode
`empacotar.py` antes de publicar. Mesma lógica de `pacoteDe()` da página: tente o arquivo; se der
erro, busque o pacote pelo `id` da proposta e troque o `src` pelo data URL.

## 3. Formato de `window.REDACAO`

```js
{
  competencias: {
    fonte: { titulo, editora, url, paginas, observacao },
    competencias: [ { numero: "I", descricao } ... 5 ],
    nota: "texto",            // como se soma a nota (0 a 200 por competência, total 1000)
    tangenciamento: "texto"   // definição oficial
  },
  propostas: [ ...37, do ano mais recente para o mais antigo... ],
  comentarios: { "<id>": { ... } }   // só os temas que já têm comentário
}
```

### Proposta

| Campo | Tipo | O que é |
|---|---|---|
| `id` | texto | `"2026_regular"`, `"2025_belem"`, `"2019_reaplicacao"` |
| `ano` | número | 2007 a 2026 |
| `aplicacao` | texto | `regular`, `reaplicacao` ou `belem` |
| `tema` | texto | o tema, sem aspas (de 2010 a 2012 a prova usa maiúsculas no tema; aqui fica em letra normal) |
| `proposta` | texto | o parágrafo "A partir da leitura dos textos motivadores..." |
| `instrucoes` | lista de textos | itens numerados ("1. ...", "4.1. ..."); alguns anos têm 7, outros 8 |
| `textos_motivadores` | lista | ver abaixo, já em ordem (I, II, III... ou 1, 2, 3...) |
| `fonte_pdf` | URL | o caderno oficial do INEP de onde a proposta saiu |
| `paginas_pdf` | lista de números | páginas desse PDF (contando de 1) |
| `imagem_pagina` | caminho | a página inteira da proposta, como está na prova (110 dpi) |
| `conferido` | sim/não | `true` = texto conferido à mão contra a imagem |

### Texto motivador

| Campo | Tipo | O que é |
|---|---|---|
| `numero` | texto | `"I"`, `"II"`... ou `"1"`, `"2"`... (2026 usa algarismos; até 2013 a prova não numera os textos e eles recebem 1, 2, 3... na ordem da página, com o título do texto no 1º parágrafo) |
| `texto` | lista de parágrafos | pode ser vazia (foto sem texto) |
| `fonte` | texto | a referência como está na prova (pode ser vazia) |
| `visual` | sim/não | o texto é (ou contém) imagem: mapa, gráfico, cartaz, foto, infográfico |
| `imagem` | caminho ou ausente | recorte do texto visual (150 dpi). Só existe se `visual` |
| `transcrito_da_imagem` | sim/não (pode faltar) | `true` = os parágrafos foram lidos da imagem e reescritos (para leitura e busca) |
| `descricao` | texto (pode faltar) | descrição da imagem, escrita por nós (para acessibilidade) |

## 4. O que a página deve mostrar

Uma aba ou seção **"Redação"**, separada das questões.

**Lista de temas.** Uma linha por proposta: ano, aplicação ("Regular", "Reaplicação", "Belém")
e o tema. Filtro por ano. Busca por palavra no tema e nos textos.

**Tela de uma proposta**, nesta ordem:
1. Título: `ENEM <ano> · <aplicação>` e o tema em destaque.
2. Botão **"Ver como está na prova"**: abre `imagem_pagina`.
3. **Textos motivadores**, um por um, com o rótulo "TEXTO I" (ou "TEXTO 1"):
   - se `visual` e há `imagem`: mostre a imagem primeiro;
   - depois os parágrafos de `texto`. Se `transcrito_da_imagem`, ponha um aviso pequeno:
     "Texto transcrito da imagem";
   - se há `descricao`: um bloco recolhível "Descrição da imagem";
   - a `fonte` em letra menor, alinhada à direita.
4. **Proposta de redação**: o parágrafo `proposta`.
5. **Instruções** (recolhível, fechado por padrão).
6. **Comentário** (se existir `comentarios[id]`), ver seção 5.
7. Link "PDF oficial do INEP" para `fonte_pdf`.

**Bloco fixo "Como a redação é corrigida"** (uma vez, no topo da aba ou num botão):
as 5 competências, o texto de `nota`, o de `tangenciamento` e a fonte com link.

**Perfis**: estudante vê tudo, exceto `comentario.professor`. Professor e administrador veem tudo.

**Exportar** (se a página já exporta questões): a proposta pode ir para o Word/impressão
como está na tela, com as imagens.

## 5. Comentários (`data/redacao/comentarios/<id>.json`)

```js
{
  id: "2026_regular",
  revisado: false,          // true só depois que uma professora revisar
  estudante: {
    entender_o_tema: "texto",                 // o que o tema pede, palavra por palavra
    palavras_chave: ["...", "..."],           // os termos que não podem sumir do texto
    tangenciamento: ["...", "..."],           // armadilhas: abordagens que fogem ou ficam parciais
    repertorios: [                            // sugestões com fonte vista
      { ideia: "texto", fonte: "referência", url: "https://..." }
    ],
    intervencao: "texto"                      // exemplo de proposta de intervenção completa
  },
  professor: ["observação", "..."]            // dicas para a aula; só professor/administrador veem
}
```

Na tela: título "Comentário" e, se `revisado` for `false`, o aviso
"Comentário ainda não revisado por professor". Seções na ordem acima, com estes rótulos:
"Como entender o tema", "Palavras-chave", "Cuidado com o tangenciamento",
"Repertórios possíveis" (cada um com a fonte e o link), "Exemplo de proposta de intervenção",
"Para o professor".

## 6. Arquivos

| Caminho | No git? | Papel |
|---|---|---|
| `data/redacao/propostas/<id>.json` | sim | uma proposta |
| `data/redacao/comentarios/<id>.json` | sim | o comentário de um tema |
| `data/redacao/competencias.json` | sim | competências, nota, tangenciamento |
| `data/redacao/img/<id>_p1.png` | sim | página inteira |
| `data/redacao/img/<id>_texto<N>.png` | sim | recorte de um texto visual |
| `data/redacao/redacao.js` | sim | tudo acima, menos as imagens, para a página |
| `data/redacao/pacotes/<id>.json` | **não** | imagens em data URL, para a página publicada |

## 7. Como os dados são feitos (para manutenção)

```
scripts/redacao/fontes.py      baixa os PDFs do INEP para .cache/enem/<ano>/
scripts/redacao/rascunho.py    acha a página da proposta, gera <id>_p1.png e um texto bruto
scripts/redacao/extrair.py     separa tema, instruções e textos; --gravar aplica ajustes.py
scripts/redacao/ajustes.py     correções feitas à mão, conferidas na imagem (transcrições, descrições);
                               "_blocos" declara a região de cada texto quando a prova não numera (até 2013)
                               "_manual": proposta inteira transcrita à mão (2009: página escaneada, sem texto)
scripts/redacao/recortar.py    recorta os textos visuais em PNG
scripts/redacao/empacotar.py   gera redacao.js e os pacotes de imagens
```
