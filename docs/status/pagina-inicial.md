# Situação: página inicial do projeto

**Link fixo (artifact privado, só a Roberta abre):** https://claude.ai/artifact/TUsWadgARCSE4PAUrQpgXK
Arquivo: `inicio.html`. Criada em 26/12/2026. `index.html` é o chatbot antigo: não mexer.

## O que a página mostra
| Interface | Situação |
|---|---|
| Banco de Questões ENEM | com link |
| Revisão das questões | "Em construção" |

Não há outra interface em uso em `docs/`: o chatbot é antigo e a revisão por arquivo baixado será substituída pela online.

## FALTA
- **Incluir o link da revisão** quando a sessão Interface o escrever em `docs/status/interface-revisao.md` (em 26/12 o
  arquivo ainda não existia). Conferir também se o nome e a frase combinam com a interface pronta.
- **A Roberta clicar em "Abrir"** na página, no computador e no celular (ver Testes).

## Como atualizar
1. `git pull`. Em `inicio.html`, procurar `LINKS DA PÁGINA`: a lista `INTERFACES` é o único lugar a editar (nome, frase, link).
   Link vazio (`""`) = "Em construção".
2. Atualizar o artifact **no mesmo link**: `get_artifact` (slug `d671d099-78f5-494a-9937-d3628d20bc02`) para ver a versão atual;
   depois `publish_files` com esse `slug`, `base_version` = versão atual e o arquivo `inicio.html` enviado como `index.html`.
   Sem o `slug`, seria criada outra página, com outro link.
3. Commit e push de `inicio.html`. O push sozinho não muda a página no ar.

Desfazer: `git revert` do commit e repetir o passo 2.

## Testes (26/12/2026)
- Playwright com o arquivo do repositório: 1280, 700, 390 (iPhone 13) e 320 px, e tema escuro em 1280. Sem erro de
  JavaScript e sem rolagem lateral; o clique em "Abrir" vai para o endereço do Banco (destino simulado).
- **Não testado:** o clique dentro do claude.ai, que exige o login dela. A documentação dos artifacts diz que link comum
  (`<a href>`) abre fora da página; não fala do caso de um artifact apontando para outro.
- Verificador: 586 pendências (nada do banco mudou nesta sessão).
