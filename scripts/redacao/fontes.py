#!/usr/bin/env python3
"""Lista das provas com redação já importadas no banco e o link oficial (INEP)
do caderno que traz a proposta. Baixa os PDFs para .cache/enem/<ano>/.

Até 2016 a redação ficava no caderno do 2º dia; de 2017 em diante, no 1º.
Até 2019 os PDFs ficam em pastas diferentes do site do INEP (links tirados da
página "provas-e-gabaritos/<ano>" do gov.br em 13/12/2026).

Uso: python scripts/redacao/fontes.py   (baixa o que faltar)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from comum import CACHE, baixar, contexto_ssl  # noqa: E402

ANTIGO = "https://download.inep.gov.br/educacao_basica/enem/provas/"
NOVO = "https://download.inep.gov.br/enem/provas_e_gabaritos/"

# id da proposta -> (ano, aplicação, URL oficial do caderno, nome no cache)
PROVAS: dict[str, tuple[int, str, str, str]] = {
    # 1998-2008: prova única (um dia, caderno amarelo), redação no mesmo caderno. Links conferidos em
    # 18/12/2026: o arquivo baixa do servidor do INEP e a capa é do ano certo (1998, 2000 e 2008 vistos em busca).
    "1998_regular": (1998, "regular", ANTIGO + "1998/1998_amarela.pdf", "1998_amarela.pdf"),
    "1999_regular": (1999, "regular", ANTIGO + "1999/1999_amarela.pdf", "1999_amarela.pdf"),
    "2000_regular": (2000, "regular", ANTIGO + "2000/2000_amarela.pdf", "2000_amarela.pdf"),
    "2001_regular": (2001, "regular", ANTIGO + "2001/2001_amarela.pdf", "2001_amarela.pdf"),
    "2002_regular": (2002, "regular", ANTIGO + "2002/2002_amarela.pdf", "2002_amarela.pdf"),
    "2003_regular": (2003, "regular", ANTIGO + "2003/2003_amarela.pdf", "2003_amarela.pdf"),
    "2004_regular": (2004, "regular", ANTIGO + "2004/2004_amarela.pdf", "2004_amarela.pdf"),
    "2005_regular": (2005, "regular", ANTIGO + "2005/2005_amarela.pdf", "2005_amarela.pdf"),
    "2006_regular": (2006, "regular", ANTIGO + "2006/2006_amarela.pdf", "2006_amarela.pdf"),
    "2007_regular": (2007, "regular", ANTIGO + "2007/2007_amarela.pdf", "2007_amarela.pdf"),
    "2008_regular": (2008, "regular", ANTIGO + "2008/2008_amarela.pdf", "2008_amarela.pdf"),
    # 2009: só a regular está no banco de questões (2º dia, caderno 7)
    "2009_regular": (2009, "regular", ANTIGO + "2009/dia2_caderno7_azul.pdf", "2009_dia2_caderno7_azul.pdf"),
    # 2010: 2º dia, caderno 7 nas duas aplicações (links de scripts/comum.py)
    "2010_regular": (2010, "regular", ANTIGO + "2010/dia2_caderno7_azul.pdf", "2010_dia2_caderno7_azul.pdf"),
    "2010_reaplicacao": (2010, "reaplicacao", ANTIGO + "2010/2010_PV_reaplicacao_PPL_D2_CD7.pdf", "2010_PV_reaplicacao_PPL_D2_CD7.pdf"),
    # 2011: 2º dia; a reaplicação/PPL fica na pasta "ppl" do INEP (caderno 6, cinza)
    "2011_regular": (2011, "regular", ANTIGO + "2011/dia2_caderno7_azul.pdf", "2011_dia2_caderno7_azul.pdf"),
    "2011_reaplicacao": (2011, "reaplicacao", "https://download.inep.gov.br/educacao_basica/enem/ppl/2011/PPL_ENEM_2011_06_CINZA.pdf", "2011_PPL_ENEM_06_CINZA.pdf"),
    # 2012: 2º dia (regular caderno 7; reaplicação/PPL caderno 6)
    "2012_regular": (2012, "regular", ANTIGO + "2012/dia2_caderno7_azul.pdf", "2012_dia2_caderno7_azul.pdf"),
    "2012_reaplicacao": (2012, "reaplicacao", ANTIGO + "2012/2012_PV_reaplicacao_PPL_D2_CD6.pdf", "2012_PV_reaplicacao_PPL_D2_CD6.pdf"),
    # 2013: 2º dia; o INEP publica o 2º dia da PPL com "D1" no nome (a capa diz 2º dia, caderno 6)
    "2013_regular": (2013, "regular", ANTIGO + "2013/dia2_caderno7_azul.pdf", "2013_dia2_caderno7_azul.pdf"),
    "2013_reaplicacao": (2013, "reaplicacao", ANTIGO + "2013/2013_PV_reaplicacao_PPL_D1_CD6.pdf", "2013_PV_reaplicacao_PPL_D2_CD6.pdf"),
    # 2014: 2º dia; a reaplicação é a PPL (caderno 6). A 3ª aplicação não entrou no banco de questões.
    "2014_regular": (2014, "regular", ANTIGO + "2014/2014_PV_impresso_D2_CD7.pdf", "2014_PV_impresso_D2_CD7.pdf"),
    "2014_reaplicacao": (2014, "reaplicacao", ANTIGO + "2014/2014_PPL_PV_D2_CD6.pdf", "2014_PPL_PV_D2_CD6.pdf"),
    # 2015: redação no caderno do 2º dia (links de scripts/comum.py, sessão download)
    "2015_regular": (2015, "regular", ANTIGO + "2015/2015_PV_impresso_D2_CD7.pdf", "2015_PV_impresso_D2_CD7.pdf"),
    "2015_reaplicacao": (2015, "reaplicacao", ANTIGO + "2015/2015_PV_reaplicacao_PPL_D2_CD13.pdf", "2015_PV_reaplicacao_PPL_D2_CD13.pdf"),
    "2016_regular": (2016, "regular", ANTIGO + "2016/2016_PV_impresso_D2_CD7.pdf", "2016_PV_impresso_D2_CD7.pdf"),
    "2016_reaplicacao": (2016, "reaplicacao", ANTIGO + "2016/2016_PV_reaplicacao_PPL_D2_CD13.pdf", "2016_PV_reaplicacao_PPL_D2_CD13.pdf"),
    "2017_regular": (2017, "regular", ANTIGO + "2017/2017_PV_impresso_D1_CD1.pdf", "2017_PV_impresso_D1_CD1.pdf"),
    "2017_reaplicacao": (2017, "reaplicacao", ANTIGO + "2017/P2_01_azul.pdf", "2017_PV_reaplicacao_PPL_D1_CD1.pdf"),
    "2018_regular": (2018, "regular", ANTIGO + "2018/2018_PV_impresso_D1_CD1.pdf", "2018_PV_impresso_D1_CD1.pdf"),
    "2018_reaplicacao": (2018, "reaplicacao", ANTIGO + "2018/2018_PV_reaplicacao_PPL_D1_CD13.pdf", "2018_PV_reaplicacao_PPL_D1_CD13.pdf"),
    "2019_regular": (2019, "regular", ANTIGO + "2019/2019_PV_impresso_D1_CD1.pdf", "2019_PV_impresso_D1_CD1.pdf"),
    "2019_reaplicacao": (2019, "reaplicacao", ANTIGO + "2019/2019_PV_reaplicacao_PPL_D1_CD1.pdf", "2019_PV_reaplicacao_PPL_D1_CD1.pdf"),
}
for _ano in range(2020, 2025):
    for _ap, _nome in (("regular", "impresso_D1_CD1"), ("reaplicacao", "reaplicacao_PPL_D1_CD1")):
        _arq = f"{_ano}_PV_{_nome}.pdf"
        PROVAS[f"{_ano}_{_ap}"] = (_ano, _ap, NOVO + _arq, _arq)
# 2025: três aplicações; a de Belém usa os dias 3/4 e a reaplicação os dias 5/6.
PROVAS["2025_regular"] = (2025, "regular", NOVO + "2025_PV_impresso_D1_CD1.pdf", "2025_PV_impresso_D1_CD1.pdf")
PROVAS["2025_belem"] = (2025, "belem", NOVO + "2025_PV_impresso_D3_CD1.pdf", "2025_PV_impresso_D3_CD1.pdf")
PROVAS["2025_reaplicacao"] = (2025, "reaplicacao", NOVO + "2025_PV_impresso_D5_CD1.pdf", "2025_PV_impresso_D5_CD1.pdf")
PROVAS["2026_regular"] = (2026, "regular", NOVO + "2026_PV_impresso_D1_CD1.pdf", "2026_PV_impresso_D1_CD1.pdf")


def caminho(pid: str) -> Path:
    ano, _, _, nome = PROVAS[pid]
    return CACHE / str(ano) / nome


def baixar_todos() -> None:
    ctx = contexto_ssl()
    for pid, (_, _, url, _) in PROVAS.items():
        destino = caminho(pid)
        baixar(url, destino, ctx)  # não baixa de novo se já existe
        print(f"{pid}: {destino.stat().st_size // 1024} KB")


if __name__ == "__main__":
    baixar_todos()
