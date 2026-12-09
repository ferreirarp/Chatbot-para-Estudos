"""Texto legível em PDFs cujas fontes não dizem que letra é cada código.

Em 2021 o INEP gerou os cadernos com fontes Type1C (CFF) recortadas de
fontes TrueType (Arial, Comic Sans...) cujos glifos se chamam "g70", "g82"...
(o número do glifo na fonte original) e sem tabela ToUnicode. O pdfminer
então devolve "(cid:12)" no lugar das letras, ou aplica a codificação padrão
onde a fonte usa a sua própria (e sai "(rodukida" em vez de "produzida").

Este módulo, ao ser importado, ensina o pdfminer a ler a tabela interna da
fonte (código -> nome do glifo) e a traduzir "gNN" pela ordem padrão de
glifos das fontes TrueType (a mesma do Macintosh: 3 = espaço, 36 = "A",
68 = "a", 98 em diante = acentuadas na ordem do Mac Roman, com os dois
glifos que a Arial não tem descontados).

Só age em fontes de texto cujos glifos se chamam "gNN" (fontes de símbolos
e de matemática ficam de fora); nos cadernos de 2022 a 2026 nenhuma fonte de
texto é assim, então eles não mudam.
"""

from __future__ import annotations

import io
import re
import struct

import pdfminer.pdffont as pf
from pdfminer.glyphlist import glyphname2unicode
from pdfminer.pdftypes import resolve1, stream_value

STD = pf.CFFFont.STANDARD_STRINGS
RE_G = re.compile(r"g(\d+)")


def glifo_truetype(n: int) -> str | None:
    """Letra do glifo n na ordem padrão das fontes TrueType (Macintosh)."""
    if 3 <= n <= 97:          # espaço ... til: ASCII 32-126
        return chr(n + 29)
    # A Arial não tem dois glifos da ordem do Mac: o espaço inseparável (172)
    # e o logotipo da maçã (210); a partir deles a numeração anda 1 e 2.
    # Conferido pelo contexto em 2021: 171 = "…" ("[…]"), 172 = "À" ("Às"),
    # 173 = "Ã" ("PLATÃO"), 191 = "fi", 200 = "Á" ("África"), 203 = "Í",
    # 207 = "Ó" ("Óleo"), 210 = "Ú" ("ANZALDÚA").
    if n >= 209:
        n += 2
    elif n >= 172:
        n += 1
    if 98 <= n <= 225:        # Ä Å Ç É ... na ordem do Mac Roman (0x80-0xFF)
        try:
            return bytes([0x80 + n - 98]).decode("mac_roman")
        except UnicodeDecodeError:
            return None
    return None


def codigos_da_fonte(dados: bytes) -> dict[int, str]:
    """Tabela interna de uma fonte CFF: código -> nome do glifo."""
    c = pf.CFFFont("x", io.BytesIO(dados))
    textos = [bytes(s).decode("latin-1") for s in c.string_index]
    nome = lambda sid: STD[sid] if sid < len(STD) else textos[sid - len(STD)]
    td, n = c.top_dict, c.nglyphs
    # charset: número do glifo (GID) -> SID do nome
    cs = td.get(15, [0])[0]
    if cs <= 2:
        return {}
    gid2sid, fmt, p = [0], dados[cs], cs + 1
    while len(gid2sid) < n:
        if fmt == 0:
            gid2sid.append(struct.unpack(">H", dados[p:p + 2])[0])
            p += 2
        else:
            primeiro = struct.unpack(">H", dados[p:p + 2])[0]
            resto = dados[p + 2] if fmt == 1 else struct.unpack(">H", dados[p + 2:p + 4])[0]
            p += 3 if fmt == 1 else 4
            gid2sid += [primeiro + k for k in range(resto + 1)]
    # encoding: código -> GID
    enc = td.get(16, [0])[0]
    if enc <= 1:
        return {}
    cod2gid, fmt, p = {}, dados[enc], enc + 1
    if fmt & 0x7F == 0:
        for g in range(1, dados[p] + 1):
            cod2gid[dados[p + g]] = g
        p += dados[p] + 1
    else:
        g = 1
        for _ in range(dados[p]):
            primeiro, resto = dados[p + 1], dados[p + 2]
            p += 2
            for k in range(resto + 1):
                cod2gid[primeiro + k] = g
                g += 1
        p += 1
    if fmt & 0x80:  # códigos extras apontando para nomes
        for _ in range(dados[p]):
            cod, sid = dados[p + 1], struct.unpack(">H", dados[p + 2:p + 4])[0]
            p += 3
            if sid in gid2sid:
                cod2gid[cod] = gid2sid.index(sid)
    return {cod: nome(gid2sid[g]) for cod, g in cod2gid.items() if g < len(gid2sid)}


def desfaz_ligaduras(texto: str) -> str:
    """"ﬁ"/"ﬂ" viram "fi"/"fl". O pdfminer põe um espaço falso depois da
    ligadura ("ﬁ gura"); como o caractere de ligadura só aparece onde a
    fonte usou ligadura, tirar esse espaço não mexe em nenhum outro texto."""
    texto = re.sub(r"ﬂ ?", "fl", re.sub(r"ﬁ ?", "fi", texto))
    # "ﬀ", "ﬃ", "ﬄ" (2020: "Eiﬀ el"): só existem em 2020, mesmo espaço falso
    texto = re.sub(r"ﬄ ?", "ffl", re.sub(r"ﬃ ?", "ffi", re.sub(r"ﬀ ?", "ff", texto)))
    # o mesmo espaço falso quando a fonte já separou f + i ("a fi gura",
    # "científi ca"); em português e espanhol "fi"/"fl" sozinho antes de
    # minúscula não existe (nenhuma ocorrência em 2022-2026)
    return re.sub(r"(?<![^\W\d_])(\w*f[il]) (?=[a-zà-ú])", r"\1", texto) if " f" in texto or "fi " in texto or "fl " in texto else texto


def _letra(nome: str) -> str | None:
    m = RE_G.fullmatch(nome)
    if m:
        return glifo_truetype(int(m.group(1)))
    u = glyphname2unicode.get(nome)
    return chr(u) if isinstance(u, int) else u


_original = pf.PDFType1Font.__init__


# Ligado pelos scripts só para provas até 2019 (em 2025 há fontes de caixa
# alta que guardam o texto em minúscula de propósito).
CORRIGIR_CAIXA = False


def _corrige_caixa(self, spec):
    """ToUnicode que troca só a caixa de uma letra ASCII (2019: códigos de
    "F", "H" e "L" mapeados para "f", "h", "l" numa fonte WinAnsi): vale a
    letra da codificação. Só mexe quando o mapa e a codificação dão a mesma
    letra em caixas diferentes."""
    if not CORRIGIR_CAIXA:
        return
    um = getattr(self, "unicode_map", None)
    mapa = getattr(um, "cid2unichr", None)
    if not mapa or resolve1(spec.get("Encoding")) is None:
        return
    trocadas, certas = [], 0
    for cod, uni in list(mapa.items()):
        if not (isinstance(cod, int) and 65 <= cod <= 122 and chr(cod).isalpha() and isinstance(uni, str) and len(uni) == 1):
            continue
        if uni == chr(cod):
            certas += 1
        elif uni.lower() == chr(cod).lower() and self.cid2unicode.get(cod) == chr(cod):
            trocadas.append(cod)
    # troca sistemática (fonte de caixa alta que guarda o texto em minúscula,
    # 2025) não é erro; só poucas letras trocadas no meio das certas é
    if trocadas and len(trocadas) * 3 <= certas:
        for cod in trocadas:
            mapa[cod] = chr(cod)


def _init(self, rsrcmgr, spec):
    _original(self, rsrcmgr, spec)
    try:
        _corrige_caixa(self, spec)
    except Exception:
        pass
    try:
        desc = resolve1(spec.get("FontDescriptor")) or {}
        ff = desc.get("FontFile3")
        if ff is None:
            return
        nomes = codigos_da_fonte(stream_value(ff).get_data())
        enc = resolve1(spec.get("Encoding"))
        if isinstance(enc, dict):
            cod = 0
            for x in resolve1(enc.get("Differences", [])) or []:
                if isinstance(x, int):
                    cod = x
                else:
                    nomes[cod] = getattr(x, "name", str(x))
                    cod += 1
        if not any(RE_G.fullmatch(n) for n in nomes.values()):
            return  # fonte com nomes normais: o pdfminer já resolve
        if re.search(r"symbol|math", self.basefont, re.I):
            return  # fontes de símbolos têm outra ordem de glifos (e já eram lidas assim em 2022-2025)
        novo = dict(self.cid2unicode)
        for cod, nome in nomes.items():
            letra = _letra(nome)
            if letra:
                novo[cod] = letra
        self.cid2unicode = novo
        # a ToUnicode dessas fontes (quando existe) é incompleta: vale a tabela da fonte
        self.unicode_map = None
    except Exception:
        return  # na dúvida, fica o comportamento original


pf.PDFType1Font.__init__ = _init


# 2017 (reaplicação, 1º dia): a Arial vem como fonte Type0 "ArialMT-Identity-H"
# sem ToUnicode; o código de cada caractere é o número do glifo na Arial
# original. Sem tabela, o pdfminer devolve "(cid:68)"; aqui o número vira letra
# pela mesma ordem TrueType de glifo_truetype (68 = "a", 101 = "É").
# Só age em fontes Arial/Times Identity sem ToUnicode, cujo texto hoje sai
# inteiro como "(cid:N)"; texto que já é lido não muda.
class _MapaTrueType:
    def get_unichr(self, cid: int) -> str:
        letra = glifo_truetype(cid)
        if letra is None:
            raise KeyError(cid)
        return letra


_original_cid = pf.PDFCIDFont.__init__


def _init_cid(self, rsrcmgr, spec, strict=False):
    _original_cid(self, rsrcmgr, spec, strict)
    try:
        if (self.unicode_map is None and "ToUnicode" not in spec
                and re.search(r"Arial|Times", self.basefont or "")
                and "Identity" in str(resolve1(spec.get("Encoding")))):
            self.unicode_map = _MapaTrueType()
    except Exception:
        pass


pf.PDFCIDFont.__init__ = _init_cid
