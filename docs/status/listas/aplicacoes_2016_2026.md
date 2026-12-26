# Aplicações do ENEM 2016-2026: Inep × banco (conferido pela sessão download em 26/12/2026)

Fonte: página "Provas e gabaritos" de cada ano no site do Inep
(`www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos/<ano>`), lida em
26/12/2026, e o `ITENS_PROVA` + dicionário dos microdados (`docs/status/listas/itens_fora_do_banco.py <ano>`).

| Ano | Aplicações na página do Inep | No banco | Falta |
|---|---|---|---|
| 2016 | regular, 2ª aplicação, 3ª (PPL) | as três | nada |
| 2017 | regular, reaplicação/PPL | as duas | nada |
| 2018 | regular, reaplicação/PPL | as duas | nada |
| 2019 | regular, reaplicação/PPL | as duas | nada |
| 2020 | regular, **digital**, reaplicação/PPL | regular, reaplicação | **digital: 185 questões novas** |
| 2021 | regular, digital, reaplicação/PPL/segunda oportunidade | regular, reaplicação | nada (digital usa os itens da impressa) |
| 2022 | regular, digital, reaplicação/PPL | regular, reaplicação | nada (idem) |
| 2023 | regular, reaplicação/PPL | as duas | nada |
| 2024 | regular, reaplicação/PPL | as duas | nada |
| 2025 | regular, Belém/Ananindeua/Marituba, reaplicação | as três | nada |
| 2026 | regular (reaplicação ainda não publicada em 26/12) | regular | nada por ora |

**2020 digital** (aplicada em 31/01 e 07/02/2021): códigos de prova 687-690 (CH), 691-694 (LC), 695-698 (MT) e
699-702 (CN), todos "(Digital)" no dicionário; nenhum dos 45/50/45/45 itens está no banco. Cadernos na página do Inep:
`2020_PV_digital_D1_CD1..4_ingles/espanhol` e `2020_PV_digital_D2_CD5..8` (com gabaritos `2020_GB_digital_...`).
Nos PDFs digitais o D1 vem separado por língua; a importação precisaria de um tipo de aplicação próprio (`digital`), a
pedir à back só se a Roberta quiser importar (regra: aplicação nova = tipo próprio).

**Provas adaptadas** (Braille, Ledor, Libras): trocam poucos itens (1 a 9 por área) em quase todos os anos (ex.: 2021
CN 915/916, 9 itens; 2020 CN 683/684, 7). Não importadas; acrescentariam poucas questões. Não conferido se têm PDF
próprio publicado.
