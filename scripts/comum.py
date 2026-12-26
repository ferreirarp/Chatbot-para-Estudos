#!/usr/bin/env python3
"""Funções compartilhadas pelos scripts: caminhos, download do INEP e leitura
do gabarito em PDF."""

from __future__ import annotations

import re
import ssl
import sys
import urllib.request
from pathlib import Path

try:
    import pypdf
except ImportError:  # pragma: no cover
    sys.exit("Instale a dependência: pip install pypdf")

RAIZ = Path(__file__).resolve().parent.parent
CACHE = RAIZ / ".cache" / "enem"
CERT_INTERMEDIARIO = Path(__file__).resolve().parent / "certs" / "rnp_icpedu_gr46_ov_tls_ca_2025.pem"
BASE_DOWNLOAD = "https://download.inep.gov.br/enem/provas_e_gabaritos/"
RESPOSTA = r"(?:[A-E]|(?i:anulad[ao]))"  # 2021: "anulada" e "ANULADO"

# Até 2019 os arquivos não ficam em BASE_DOWNLOAD nem seguem o padrão de nome.
# Endereços reais tirados da página do INEP de cada ano (lida em 10/12/2026):
# https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos/<ano>
# (ano, aplicação, dia, caderno) -> (prova, gabarito), relativos a BASE_INEP.
BASE_INEP = "https://download.inep.gov.br/"
URLS_ATE_2019 = {
    # 2009: página do INEP lida em 14/12/2026. O gabarito em PDF traz os 4 cadernos
    # lado a lado (ler_gabarito não separa); None = gabarito vem do ITENS_PROVA.
    (2009, "regular", 1, 1): ("educacao_basica/enem/provas/2009/dia1_caderno1_azul.pdf", None),
    (2009, "regular", 2, 7): ("educacao_basica/enem/provas/2009/dia2_caderno7_azul.pdf", None),
    # 2010: sem gabarito em tabela de texto; None = gabarito pelo ITENS_PROVA
    # dos microdados (importar_microdados.gabarito_dos_itens). Links da sessão download.
    (2010, "regular", 1, 1): ("educacao_basica/enem/provas/2010/dia1_caderno1_azul.pdf", None),
    (2010, "regular", 2, 7): ("educacao_basica/enem/provas/2010/dia2_caderno7_azul.pdf", None),
    (2010, "reaplicacao", 1, 1): ("educacao_basica/enem/provas/2010/2010_PV_reaplicacao_PPL_D1_CD1.pdf", None),
    (2010, "reaplicacao", 2, 7): ("educacao_basica/enem/provas/2010/2010_PV_reaplicacao_PPL_D2_CD7.pdf", None),
    # 2011 2ª aplicação: sem gabarito publicado; gabarito pelo ITENS_PROVA (códigos 133-136)
    (2011, "reaplicacao", 1, 3): ("educacao_basica/enem/ppl/2011/PPL_ENEM_2011_03_BRANCO.pdf", None),
    (2011, "reaplicacao", 2, 6): ("educacao_basica/enem/ppl/2011/PPL_ENEM_2011_06_CINZA.pdf", None),
    # 2011-2015: páginas do INEP lidas em 13/12/2026 (sessão download)
    (2011, "regular", 1, 1): ("educacao_basica/enem/provas/2011/dia1_caderno1_azul.pdf",
                              "educacao_basica/enem/gabaritos/2011/01_AZUL_GABARITO.pdf"),
    (2011, "regular", 2, 7): ("educacao_basica/enem/provas/2011/dia2_caderno7_azul.pdf",
                              "educacao_basica/enem/gabaritos/2011/07_AZUL_GABARITO.pdf"),
    (2012, "regular", 1, 1): ("educacao_basica/enem/provas/2012/dia1_caderno1_azul.pdf",
                              "educacao_basica/enem/gabaritos/2012/dia1_azul.pdf"),
    (2012, "regular", 2, 7): ("educacao_basica/enem/provas/2012/dia2_caderno7_azul.pdf",
                              "educacao_basica/enem/gabaritos/2012/dia2_azul.pdf"),
    (2012, "reaplicacao", 1, 3): ("educacao_basica/enem/provas/2012/2012_PV_reaplicacao_PPL_D1_CD3.pdf",
                                  "educacao_basica/enem/ppl/2012/p2_dia1_branco_2012.pdf"),
    (2012, "reaplicacao", 2, 6): ("educacao_basica/enem/provas/2012/2012_PV_reaplicacao_PPL_D2_CD6.pdf",
                                  "educacao_basica/enem/ppl/2012/p2_dia2_cinza_2012.pdf"),
    (2013, "regular", 1, 1): ("educacao_basica/enem/provas/2013/dia1_caderno1_azul.pdf",
                              "educacao_basica/enem/gabaritos/2013/dia1_azul.pdf"),
    (2013, "regular", 2, 7): ("educacao_basica/enem/provas/2013/dia2_caderno7_azul.pdf",
                              "educacao_basica/enem/gabaritos/2013/dia2_azul.pdf"),
    (2013, "reaplicacao", 1, 3): ("educacao_basica/enem/provas/2013/2013_PV_reaplicacao_PPL_D1_CD3.pdf",
                                  "educacao_basica/enem/ppl/2013/gabarito_enem_ppl_2013_dia1_branca.pdf"),
    # o INEP publica a prova do 2º dia com "D1" no nome; a capa diz 2º dia, caderno 6
    (2013, "reaplicacao", 2, 6): ("educacao_basica/enem/provas/2013/2013_PV_reaplicacao_PPL_D1_CD6.pdf",
                                  "educacao_basica/enem/ppl/2013/gabarito_enem_ppl_2013_dia2_cinza.pdf"),
    (2014, "regular", 1, 1): ("educacao_basica/enem/provas/2014/2014_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2014/CADERNO_1_AZUL_SABADO.pdf"),
    (2014, "regular", 2, 7): ("educacao_basica/enem/provas/2014/2014_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2014/CADERNO_7_AZUL_DOMINGO.pdf"),
    (2014, "reaplicacao", 1, 3): ("educacao_basica/enem/provas/2014/2014_PPL_PV_D1_CD3.pdf",
                                  "educacao_basica/enem/provas/2014/2014_PPL_GB_D1_CD3.pdf"),
    (2014, "reaplicacao", 2, 6): ("educacao_basica/enem/provas/2014/2014_PPL_PV_D2_CD6.pdf",
                                  "educacao_basica/enem/provas/2014/2014_PPL_GB_D2_CD6.pdf"),
    # 2014 3ª aplicação: página do INEP de 2014 lida em 16/12/2026 (sessão back)
    (2014, "terceira", 1, 3): ("educacao_basica/enem/provas/2014/2014_PV_terceira_aplicacao_D1_CD3.pdf",
                               "educacao_basica/enem/provas/2014/2014_GB_terceira_aplicacao_D1_CD3.pdf"),
    (2014, "terceira", 2, 6): ("educacao_basica/enem/provas/2014/2014_PV_terceira_aplicacao_D2_CD6.pdf",
                               "educacao_basica/enem/provas/2014/2014_GB_terceira_aplicacao_D2_CD6.pdf"),
    # 2016 2ª aplicação (dez./2016, escolas ocupadas): links da página do INEP de 2016, conferidos pela
    # sessão download em 19/12/2026. D1 caderno 2 amarelo e D2 caderno 7 azul, com gabarito próprio.
    (2016, "segunda", 1, 2): ("educacao_basica/enem/provas/2016/P2_02_AMARELO_CH_CN_2016_REG.pdf",
                              "educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_1_02_AMARELO_2.pdf"),
    (2016, "segunda", 2, 7): ("educacao_basica/enem/provas/2016/P2_07_AZUL_LC_MT_2016_REG.pdf",
                              "educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_2_07_AZUL_2.pdf"),
    # 2020 aplicação digital: página do INEP de 2020 lida em 26/12/2026 (sessão back), seção
    # "Aplicação digital". Cadernos azuis: D1 CD1 (aqui a versão com inglês; espanhol em URLS_ESPANHOL)
    # e D2 CD7 (um arquivo só). Cores conferidas no gabarito de cada caderno.
    (2020, "digital", 1, 1): ("enem/provas_e_gabaritos/2020_PV_digital_D1_CD1_ingles.pdf",
                              "enem/provas_e_gabaritos/2020_GB_digital_D1_CD1_ingles.pdf"),
    (2020, "digital", 2, 7): ("enem/provas_e_gabaritos/2020_PV_digital_D2_CD7.pdf",
                              "enem/provas_e_gabaritos/2020_GB_digital_D2_CD7.pdf"),
    (2015, "regular", 1, 1): ("educacao_basica/enem/provas/2015/2015_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2015/CADERNO_1_AZUL_SABADO.pdf"),
    (2015, "regular", 2, 7): ("educacao_basica/enem/provas/2015/2015_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2015/CADERNO_7_AZUL_DOMINGO.pdf"),
    (2015, "reaplicacao", 1, 9): ("educacao_basica/enem/provas/2015/2015_PV_reaplicacao_PPL_D1_CD9.pdf",
                                  "educacao_basica/enem/ppl/2015/GAB_ENEM2015_2aAPLICACAO_DIA1_CADERNO_9.pdf"),
    (2015, "reaplicacao", 2, 13): ("educacao_basica/enem/provas/2015/2015_PV_reaplicacao_PPL_D2_CD13.pdf",
                                   "educacao_basica/enem/ppl/2015/GAB_ENEM2015_2aAPLICACAO_DIA2_CADERNO_13.pdf"),
    (2016, "regular", 1, 1): ("educacao_basica/enem/provas/2016/2016_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_1_01_AZUL.pdf"),
    (2016, "regular", 2, 7): ("educacao_basica/enem/provas/2016/2016_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_2_07_AZUL.pdf"),
    (2016, "reaplicacao", 1, 9): ("educacao_basica/enem/provas/2016/2016_PV_reaplicacao_PPL_D1_CD9.pdf",
                                  "educacao_basica/enem/ppl/2016/gabarito_caderno_branco_9_2016.pdf"),
    (2016, "reaplicacao", 2, 13): ("educacao_basica/enem/provas/2016/2016_PV_reaplicacao_PPL_D2_CD13.pdf",
                                   "educacao_basica/enem/ppl/2016/gabarito_caderno_cinza_13_2016.pdf"),
    (2017, "regular", 1, 1): ("educacao_basica/enem/provas/2017/2017_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2017/cad_1_gabarito_azul_5112017.pdf"),
    (2017, "regular", 2, 7): ("educacao_basica/enem/provas/2017/2017_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2017/cad_7_gabarito_azul_12112017.pdf"),
    (2017, "reaplicacao", 1, 1): ("educacao_basica/enem/provas/2017/P2_01_azul.pdf",
                                  "educacao_basica/enem/gabaritos/2017/gab_enem2017_2_dia1_Azul.pdf"),
    (2017, "reaplicacao", 2, 7): ("educacao_basica/enem/provas/2017/2017_PV_reaplicacao_PPL_D2_CD7.pdf",
                                  "educacao_basica/enem/ppl/2017/gabaritos/GAB_ENEM_2017_2_APL_DIA_2_Azul_cad-7.pdf"),
    (2018, "regular", 1, 1): ("educacao_basica/enem/provas/2018/2018_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2018/GAB_ENEM_2018_DIA_1_AZUL.pdf"),
    (2018, "regular", 2, 7): ("educacao_basica/enem/provas/2018/2018_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2018/GAB_ENEM_2018_DIA_2_AZUL.pdf"),
    (2018, "reaplicacao", 1, 13): ("educacao_basica/enem/provas/2018/2018_PV_reaplicacao_PPL_D1_CD13.pdf",
                                   "educacao_basica/enem/gabaritos/2018/GAB_ENEM_2018_DIA_1_P2_Azul.pdf"),
    (2018, "reaplicacao", 2, 19): ("educacao_basica/enem/provas/2018/2018_PV_reaplicacao_PPL_D2_CD19.pdf",
                                   "educacao_basica/enem/gabaritos/2018/GAB_ENEM_2018_DIA_2_P2_Azul.pdf"),
    (2019, "regular", 1, 1): ("educacao_basica/enem/provas/2019/2019_PV_impresso_D1_CD1.pdf",
                              "educacao_basica/enem/gabaritos/2019/gabarito_1_dia_caderno_1_azul_aplicacao_regular.pdf"),
    (2019, "regular", 2, 7): ("educacao_basica/enem/provas/2019/2019_PV_impresso_D2_CD7.pdf",
                              "educacao_basica/enem/gabaritos/2019/gabarito_2_dia_caderno_7_azul_aplicacao_regular.pdf"),
    (2019, "reaplicacao", 1, 1): ("educacao_basica/enem/provas/2019/2019_PV_reaplicacao_PPL_D1_CD1.pdf",
                                  "educacao_basica/enem/ppl/2019/gabaritos/gabarito_1_dia_caderno_1_azul_2_aplicacao.pdf"),
    (2019, "reaplicacao", 2, 7): ("educacao_basica/enem/provas/2019/2019_PV_reaplicacao_PPL_D2_CD7.pdf",
                                  "educacao_basica/enem/ppl/2019/gabaritos/gabarito_2_dia_caderno_7_azul_2_aplicacao.pdf"),
}

# Aplicação digital de 2020, 1º dia: o INEP publica a prova e o gabarito em dois arquivos por caderno, um
# com as questões de inglês e outro com as de espanhol. O de inglês fica em URLS_ATE_2019; o de espanhol,
# aqui (mesma página e mesma data de leitura). Relativos a BASE_INEP.
URLS_ESPANHOL = {
    (2020, "digital", 1, 1): ("enem/provas_e_gabaritos/2020_PV_digital_D1_CD1_espanhol.pdf",
                              "enem/provas_e_gabaritos/2020_GB_digital_D1_CD1_espanhol.pdf"),
}


def contexto_ssl() -> ssl.SSLContext:
    """Verificação TLS normal + o certificado intermediário que o servidor do
    INEP deixa de enviar (cadeia incompleta). Nunca desliga a verificação."""
    ctx = ssl.create_default_context()
    if CERT_INTERMEDIARIO.exists():
        ctx.load_verify_locations(cafile=str(CERT_INTERMEDIARIO))
    return ctx


def baixar(url: str, destino: Path, ctx: ssl.SSLContext) -> Path:
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "extrair-enem/1.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=120) as resp:
        dados = resp.read()
    destino.write_bytes(dados)
    return destino


def ler_gabarito(pdf: Path) -> dict:
    """Retorna {numero: resposta} e {numero: {"ingles": x, "espanhol": y}}."""
    texto = "\n".join(
        p.extract_text(extraction_mode="layout") for p in pypdf.PdfReader(str(pdf)).pages
    )
    comum: dict[int, str] = {}
    linguas: dict[int, dict[str, str]] = {}
    for linha in texto.splitlines():
        # O pypdf às vezes separa dígitos de um mesmo número ("11  0" = 110).
        # As colunas da tabela ficam separadas por muitos espaços; dígitos
        # separados por até 2 espaços pertencem ao mesmo número.
        linha = re.sub(r"(?<=\d) {1,2}(?=\d)", "", linha)
        tokens = re.findall(rf"\d+|{RESPOSTA}\b", linha)
        # Linha com língua estrangeira: num, inglês, espanhol, [num, resp]
        if (len(tokens) >= 3 and tokens[0].isdigit() and not tokens[1].isdigit()
                and not tokens[2].isdigit() and (int(tokens[0]) <= 5 or 91 <= int(tokens[0]) <= 95)):
            # 1-5: língua no 1º dia (2017+); 91-95: no 2º dia (até 2016)
            linguas[int(tokens[0])] = {"ingles": tokens[1], "espanhol": tokens[2]}
            tokens = tokens[3:]
        i = 0
        while i + 1 < len(tokens):
            if tokens[i].isdigit() and not tokens[i + 1].isdigit():
                comum[int(tokens[i])] = tokens[i + 1]
                i += 2
            else:
                i += 1
    return {"comum": comum, "linguas": linguas}


def normalizar_resposta(r: str | None) -> tuple[str | None, bool]:
    if r is None:
        return None, False
    if r.lower().startswith("anulad"):
        return None, True
    return r, False
