# Regras: fontes e downloads (áreas download e redação)

- PDFs do INEP: `baixar()` de `scripts/comum.py` (curl falha no certificado). 1998-2008:
  `https://download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf`, com `baixar()` e `contexto_ssl()`.
- Páginas do Inep: `www.gov.br/inep/...` (sem "www" não resolve aqui).
- Link de gabarito errado no Inep: usar outro caderno com gabarito próprio (nunca montar o link à mão).
- Microdados (até 2 GB): ler só os arquivos necessários do zip remoto com `ArquivoRemoto`
  (`scripts/importar_microdados.py`).
- Gabarito e habilidade de fonte nova: conferir com os microdados (`ITENS_PROVA` ou `TX_GABARITO_OBJETIVA`);
  "Anulado" no PDF = "X" nos microdados.
- Tabela em PDF de relatório: `pdftotext -layout` (`pypdf` pode trocar a ordem); valor faltando ou divergente:
  conferir na imagem da página.
- Aplicação nova (2ª, 3ª, Belém...): pedir à back um tipo próprio; nunca reaproveitar rótulo de outra aplicação.
