# Regras: extração (área back)

- Aplicação nova (2ª, 3ª, Belém...): criar um tipo próprio; nunca reaproveitar rótulo de outra aplicação.
- Mudança no extrator/estruturador: comparar antigo × novo em todos os anos afetados
  (`scripts/ferramentas/comparar_extracao/`) e conferir à vista as imagens que mudaram; gravar só onde o repositório
  é igual à saída antiga e a questão não tem edição em `edicoes.json`.
- Conserto de um ano só: atrás de opção do perfil daquele ano (`ate_ano`, flags como `FUNDO_2010`) ou do extrator antigo.
- Ao reextrair: apagar imagens que deixaram de existir, buscar referências a elas e avisar em `correcao.md` os nomes
  de figura que mudaram.
- PDFs do INEP: `baixar()` de `scripts/comum.py` (curl falha no certificado).
