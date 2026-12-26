#!/usr/bin/env python3
"""Importa dos Microdados do ENEM (INEP) os dados oficiais de cada questão:
habilidade da Matriz de Referência, parâmetros da TRI (dificuldade b,
discriminação a, acerto ao acaso c) e se a questão foi descartada da nota.

    python scripts/importar_microdados.py --ano 2023

O pacote de microdados tem centenas de MB; o script baixa por partes (HTTP
Range) só o ITENS_PROVA_<ano>.csv e a Matriz de Referência.

Para cada prova já extraída em data/enem/<ano>/, descobre o código da prova
nos microdados (CO_PROVA) comparando o gabarito questão a questão: só aceita
um código cujo gabarito bate com 100% das questões da área.

Também estima, para cada área, a conversão da proficiência (θ) para a nota
do ENEM daquele ano: nota = k·θ + m. O INEP calcula θ por EAP (TRI de 3
parâmetros, priori normal padrão, 40 pontos de quadratura); k e m variam por
área e ano e não vêm publicados, então são obtidos por regressão sobre uma
amostra de candidatos dos microdados e validados em outra amostra. Em 2023 o
erro máximo de reprodução da nota oficial foi de 0,05 ponto.

Gera:
  data/enem/oficial/<ano>_<aplicacao>_D<dia>_CD<caderno>.json
  data/enem/oficial/<ano>_escala_notas.json   (k e m por área)
  data/matrizes/enem2009.json        (texto das habilidades H1–H30 por área)
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import io
import json
import math
import re
import statistics
import ssl
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import CACHE, RAIZ, contexto_ssl  # noqa: E402

DADOS = RAIZ / "data" / "enem"
URL_MICRODADOS = "https://download.inep.gov.br/microdados/microdados_enem_{ano}.zip"
SIGLA = {
    "Linguagens, Códigos e suas Tecnologias": "LC",
    "Ciências Humanas e suas Tecnologias": "CH",
    "Ciências da Natureza e suas Tecnologias": "CN",
    "Matemática e suas Tecnologias": "MT",
}
MATRIZ_ARQ = RAIZ / "data" / "matrizes" / "enem2009.json"
ORDEM_MATRIZ = ["LC", "MT", "CN", "CH"]  # ordem dos blocos H1–H30 no PDF da matriz
LINGUA = {"0": "ingles", "1": "espanhol"}
# Aplicação digital (2020): a prova de LC tem duas versões (TP_VERSAO_DIGITAL 0 = com inglês,
# 1 = com espanhol), e as 40 questões comuns estão em ordem diferente em cada uma. O caderno do
# banco é o PDF da versão com inglês; da outra versão entram só as 5 questões de espanhol. Aqui
# fica a ordem completa de cada versão, para ler as respostas de cada candidato na ordem dele:
# código da prova -> versão -> linhas do ITENS_PROVA em ordem de posição.
VERSOES_DIGITAIS: dict[str, dict[str, list[dict]]] = {}


# ------------------------------------------------------------ zip remoto
class ArquivoRemoto(io.RawIOBase):
    """Arquivo HTTP com leitura por partes, para abrir um .zip sem baixá-lo."""

    def __init__(self, url: str, ctx: ssl.SSLContext):
        self.url, self.ctx, self.pos = url, ctx, 0
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), context=ctx) as r:
            self.tamanho = int(r.headers["Content-Length"])

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.tamanho + off
        return self.pos

    def readinto(self, b):
        n = min(len(b), self.tamanho - self.pos)
        if n <= 0:
            return 0
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{self.pos + n - 1}"})
        with urllib.request.urlopen(req, context=self.ctx, timeout=120) as r:
            dados = r.read()
        b[:len(dados)] = dados
        self.pos += len(dados)
        return len(dados)


def abrir_resultados(ano: int, ctx):
    """Abre o CSV de resultados dentro do pacote de microdados, como fluxo de
    bytes. Lê por partes, pela rede; se o arquivo usar Deflate64 (2025), que o
    zipfile do Python não lê, baixa o pacote inteiro uma vez para o cache e
    descompacta com o `unzip` do sistema."""
    z = zipfile.ZipFile(io.BufferedReader(ArquivoRemoto(URL_MICRODADOS.format(ano=ano), ctx), 1 << 20))
    info = next(i for i in z.infolist() if re.search(rf"(MICRODADOS_ENEM|RESULTADOS)_{ano}\.csv$", i.filename, re.I))  # 2016: minúsculas
    try:
        return z.open(info)
    except NotImplementedError:
        pacote = CACHE / str(ano) / f"microdados_enem_{ano}.zip"
        if not pacote.exists() or pacote.stat().st_size != ArquivoRemoto(URL_MICRODADOS.format(ano=ano), ctx).tamanho:
            print(f"  baixando o pacote completo de {ano} (compressão Deflate64)...", flush=True)
            pacote.parent.mkdir(parents=True, exist_ok=True)
            req = urllib.request.Request(URL_MICRODADOS.format(ano=ano), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, context=ctx, timeout=600) as r, pacote.open("wb") as out:
                while bloco := r.read(1 << 22):
                    out.write(bloco)
        proc = subprocess.Popen(["unzip", "-p", str(pacote), info.filename], stdout=subprocess.PIPE)
        return proc.stdout


def extrair_do_zip(ano: int, padrao: str, destino: Path, ctx) -> Path:
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    z = zipfile.ZipFile(io.BufferedReader(ArquivoRemoto(URL_MICRODADOS.format(ano=ano), ctx), 1 << 20))
    alvo = next((i for i in z.infolist() if not i.is_dir() and re.search(padrao, i.filename, re.I)), None)
    if alvo is None:
        sys.exit(f"{padrao!r} não encontrado nos microdados de {ano}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(z.read(alvo))
    return destino


# ------------------------------------------- gabarito tirado do ITENS_PROVA
# Provas sem gabarito em tabela de texto que `ler_gabarito` leia (2009: 4
# cadernos lado a lado; 2010: só o caderno "com_gab"; 2011 2ª aplicação: sem
# gabarito publicado). Nesses anos o CO_POSICAO do ITENS_PROVA já é o número
# da questão no caderno (1-180) e TP_LINGUA marca inglês (0) e espanhol (1).
# Códigos CO_PROVA conferidos pela sessão download (docs/status/download.md).
PROVAS_ITENS = {
    (2009, "regular"): range(49, 65),
    (2010, "regular"): range(85, 101),
    (2010, "reaplicacao"): range(101, 117),
    (2011, "regular"): range(117, 133),  # tem gabarito em PDF; fica para conferência
    (2011, "reaplicacao"): (133, 134, 135, 136),  # inferido: o dicionário de 2011 não lista
}


def gabarito_dos_itens(ano: int, aplicacao: str, dia: int, cor: str, ctx=None) -> dict:
    """Gabarito de um caderno a partir do ITENS_PROVA, no mesmo formato de
    `comum.ler_gabarito`: {"comum": {n: letra}, "linguas": {n: {"ingles", "espanhol"}}}.
    Questão anulada ("X") vira "Anulado", como no PDF do gabarito."""
    if (ano, aplicacao) not in PROVAS_ITENS:
        sys.exit(f"Sem códigos de prova do ITENS_PROVA para {ano} {aplicacao} (ver PROVAS_ITENS).")
    csv_itens = extrair_do_zip(ano, rf"ITENS_PROVA_{ano}\.csv$",
                               CACHE / str(ano) / "microdados" / f"ITENS_PROVA_{ano}.csv", ctx or contexto_ssl())
    faixa = range(1, 91) if dia == 1 else range(91, 181)
    comum: dict[int, str] = {}
    linguas: dict[int, dict[str, str]] = {}
    provas_usadas: dict[str, set] = {}  # área -> códigos de prova usados
    with csv_itens.open(encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter=";"):
            n = int(r["CO_POSICAO"])
            if (int(r["CO_PROVA"]) not in PROVAS_ITENS[(ano, aplicacao)] or n not in faixa
                    or r["TX_COR"].strip().casefold() != cor.casefold()):
                continue
            provas_usadas.setdefault(r["SG_AREA"], set()).add(r["CO_PROVA"])
            letra = "Anulado" if r["TX_GABARITO"].strip().upper() == "X" else r["TX_GABARITO"].strip()
            lingua = LINGUA.get((r.get("TP_LINGUA") or "").strip())
            if lingua:
                linguas.setdefault(n, {})[lingua] = letra
            elif n in comum:
                sys.exit(f"Q{n} aparece em mais de uma prova ({provas_usadas}); cor {cor!r} ambígua.")
            else:
                comum[n] = letra
    # Cada área do dia precisa vir de um único código de prova.
    if not comum or any(len(c) != 1 for c in provas_usadas.values()):
        sys.exit(f"ITENS_PROVA {ano} {aplicacao} D{dia} cor {cor!r}: provas encontradas {provas_usadas}")
    return {"comum": comum, "linguas": linguas}


# ------------------------------------------------- escala de notas (θ → nota)
# Áreas SEM escala, de propósito (decisão da Roberta, 22/12/2026). Nelas a nota
# oficial (NU_NOTA_*) não é reproduzida com os parâmetros a, b, c publicados no
# ITENS_PROVA: o erro é de dezenas de pontos mesmo usando só a prova regular,
# enquanto nas outras áreas fica abaixo de 0,06 ponto. Foram descartadas como
# causa: mistura de provas, ordem das questões, constante D, questão anulada ou
# descartada, priori diferente de N(0, 1) e uma questão isolada com parâmetro
# errado. Conclusão provável: o Inep usou no cálculo parâmetros diferentes dos
# publicados (os microdados de 2017-2019 foram republicados depois de
# adaptados). Gravar uma escala aproximada daria "nota equivalente" errada em
# dezenas de pontos, então essas áreas ficam com nota_equivalente = null.
# Detalhes: docs/status/back.md, seção "Escala de notas". O motivo vai para o
# campo "sem_escala" de <ano>_escala_notas.json; --refazer-escala tenta de novo.
MOTIVO_SEM_ESCALA = ("os parâmetros TRI publicados pelo Inep no ITENS_PROVA não reproduzem a nota oficial "
                     "(erro mediano de {erro} pontos, mesmo só com a prova regular); sem nota equivalente "
                     "nesta área. Diagnóstico de 22/12/2026 em docs/status/back.md")
SEM_ESCALA = {  # (ano, área): erro mediano medido no diagnóstico, em pontos
    (2011, "CN"): 17, (2013, "MT"): 16, (2017, "CH"): 12, (2017, "CN"): 13,
    (2017, "MT"): 43, (2018, "CN"): 8, (2019, "MT"): 21,
}

PONTOS = [-4 + 8 * i / 39 for i in range(40)]  # 40 pontos de quadratura
PRIORI = [math.exp(-t * t / 2) for t in PONTOS]  # normal padrão


def theta_eap(itens: list[tuple[float, float, float]], acertos: list[bool]) -> float:
    """Proficiência por EAP (TRI 3PL, D = 1), como no cálculo oficial."""
    num = den = 0.0
    for t, w in zip(PONTOS, PRIORI):
        L = w
        for (a, b, c), x in zip(itens, acertos):
            p = c + (1 - c) / (1 + math.exp(-a * (t - b)))
            L *= p if x else 1 - p
        num += t * L
        den += L
    return num / den


def amostra_participantes(ano: int, ctx, linhas: int = 60000) -> Path:
    destino = CACHE / str(ano) / "microdados" / f"participantes_amostra_{linhas}.csv"
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    # até 2023: MICRODADOS_ENEM_<ano>.csv; desde 2024 as respostas e notas
    # ficam em RESULTADOS_<ano>.csv (o perfil foi para PARTICIPANTES_<ano>.csv)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with abrir_resultados(ano, ctx) as f, destino.open("wb") as out:
        for i, linha in enumerate(f):
            out.write(linha)
            if i >= linhas:
                break
    return destino


def pares_theta_nota(sigla: str, codigos: list[str], por_prova: dict, participantes: list[dict], limite: int):
    pares = []
    for p in participantes:
        cod, nota, resp = p.get(f"CO_PROVA_{sigla}"), p.get(f"NU_NOTA_{sigla}"), p.get(f"TX_RESPOSTAS_{sigla}")
        if cod not in codigos or not nota or not resp or float(nota) <= 0:
            continue
        lingua = LINGUA.get(p.get("TP_LINGUA", "")) if sigla == "LC" else None
        if cod in VERSOES_DIGITAIS:
            # digital: o candidato fez a versão da língua dele (0 inglês, 1 espanhol; conferido pelo
            # TX_GABARITO_LC em 1.710 candidatos). O vetor traz inglês 1-5, espanhol 1-5 ("99999" na
            # língua não escolhida) e as 40 comuns na ordem da versão dele.
            versao = p.get("TP_LINGUA", "")
            linhas = VERSOES_DIGITAIS[cod].get(versao, [])
            if len(resp) == len(linhas) + 5:
                resp = resp[:5] + resp[10:] if versao == "0" else resp[5:]
            if not linhas or len(linhas) != len(resp):
                continue
            usar = [(r, resp[i]) for i, r in enumerate(linhas)
                    if r["IN_ITEM_ABAN"] != "1" and r["TX_GABARITO"] in "ABCDE"]
            itens = [(float(r["NU_PARAM_A"]), float(r["NU_PARAM_B"]), float(r["NU_PARAM_C"])) for r, _ in usar]
            pares.append((theta_eap(itens, [x == r["TX_GABARITO"] for r, x in usar]), float(nota)))
            if len(pares) >= limite:
                break
            continue
        linhas = sorted(
            (r for k, r in por_prova[cod].items() if "-" not in k or k.endswith(f"-{lingua}")),
            key=lambda r: int(r["CO_POSICAO"]))
        if sigla == "LC" and len(resp) == len(por_prova[cod]) and len(linhas) != len(resp):
            # 2021: o vetor traz as duas línguas (inglês 1-5, espanhol 1-5, e
            # depois as comuns), com "99999" na que o candidato não escolheu
            ordem = {"": 1, "ingles": 0, "espanhol": 1}
            p0 = min(int(r["CO_POSICAO"]) for r in por_prova[cod].values())  # 1 (2017+) ou 91 (até 2016)
            todas = sorted(por_prova[cod].items(), key=lambda kv: (
                int(kv[1]["CO_POSICAO"]) > p0 + 4, ordem.get(kv[0].split("-")[1] if "-" in kv[0] else "", 1),
                int(kv[1]["CO_POSICAO"])))
            pares_lr = [(r, resp[i]) for i, (k, r) in enumerate(todas)
                        if "-" not in k or k.endswith(f"-{lingua}")]
            linhas, resp = [r for r, _ in pares_lr], "".join(x for _, x in pares_lr)
        if len(linhas) != len(resp):
            continue  # formato do vetor de respostas diferente do esperado
        usar = [(r, resp[i]) for i, r in enumerate(linhas)
                if r["IN_ITEM_ABAN"] != "1" and r["TX_GABARITO"] in "ABCDE"]
        itens = [(float(r["NU_PARAM_A"]), float(r["NU_PARAM_B"]), float(r["NU_PARAM_C"])) for r, _ in usar]
        pares.append((theta_eap(itens, [x == r["TX_GABARITO"] for r, x in usar]), float(nota)))
        if len(pares) >= limite:
            break
    return pares


def validar_prova(sigla, codigos, escala, por_prova, participantes) -> dict:
    """Confere a escala da área nos candidatos que fizeram ESTA prova."""
    pares = pares_theta_nota(sigla, codigos, por_prova, participantes, 500)
    if not pares:
        return {"candidatos": 0}
    erros = [abs(escala["k"] * t + escala["m"] - y) for t, y in pares]
    return {"candidatos": len(pares), "erro_maximo": round(max(erros), 3),
            "acima_de_1_ponto": sum(e > 1.0 for e in erros)}


def amostra_dirigida(ano: int, ctx, codigos: dict[str, set], minimo: int = 40,
                     max_linhas: int = 6_000_000) -> Path:
    """Percorre o arquivo de resultados até juntar `minimo` candidatos de cada
    código pedido (provas com poucos participantes, como a reaplicação)."""
    chave = "_".join(sorted(c for cs in codigos.values() for c in cs))
    destino = CACHE / str(ano) / "microdados" / f"amostra_codigos_{chave}.csv"
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    contagem = {(a, c): 0 for a, cs in codigos.items() for c in cs}
    with abrir_resultados(ano, ctx) as f, destino.open("wb") as out:
        cab = f.readline()
        out.write(cab)
        nomes = cab.decode("latin-1").strip().split(";")
        idx = {a: nomes.index(f"CO_PROVA_{a}") for a in codigos}
        for n, linha in enumerate(f):
            campos = linha.decode("latin-1").split(";")
            util = False
            for a, i in idx.items():
                k = (a, campos[i])
                if k in contagem and contagem[k] < minimo:
                    contagem[k] += 1
                    util = True
            if util:
                out.write(linha)
            if all(v >= minimo for v in contagem.values()) or n > max_linhas:
                break
    print(f"  amostra dirigida: {dict((f'{a}:{c}', v) for (a, c), v in contagem.items())} ({n + 1} linhas lidas)")
    return destino


def estimar_escala(sigla: str, codigos: list[str], por_prova: dict, participantes: list[dict]) -> dict | None:
    """Ajusta nota = k·θ + m para uma área e valida em candidatos não usados."""
    pares = pares_theta_nota(sigla, codigos, por_prova, participantes, 3000)
    if len(pares) < 600:
        print(f"  escala {sigla}: candidatos insuficientes na amostra ({len(pares)})")
        return None
    ajuste, teste = pares[: len(pares) // 2], pares[len(pares) // 2:]
    mx = statistics.mean(t for t, _ in ajuste)
    my = statistics.mean(y for _, y in ajuste)
    k = sum((t - mx) * (y - my) for t, y in ajuste) / sum((t - mx) ** 2 for t, _ in ajuste)
    m = my - k * mx
    # Ajuste robusto: descarta os poucos casos extremos (nota máxima, em que a
    # integração numérica fica no limite de θ = 4) e refaz a regressão.
    residuos = [abs(k * t + m - y) for t, y in ajuste]
    limpos = [par for par, r in zip(ajuste, residuos) if r <= 1.0]
    if len(limpos) >= 0.99 * len(ajuste):
        mx = statistics.mean(t for t, _ in limpos)
        my = statistics.mean(y for _, y in limpos)
        k = sum((t - mx) * (y - my) for t, y in limpos) / sum((t - mx) ** 2 for t, _ in limpos)
        m = my - k * mx
    erros = sorted(abs(k * t + m - y) for t, y in teste)
    fora = sum(e > 1.0 for e in erros)
    escala = {"k": round(k, 4), "m": round(m, 4), "n_ajuste": len(ajuste), "n_validacao": len(teste),
              "erro_mediano": round(statistics.median(erros), 3), "erro_maximo": round(erros[-1], 3),
              "acima_de_1_ponto": fora}
    if fora > 0.005 * len(erros):
        print(f"  escala {sigla}: reprodução imprecisa ({fora} de {len(erros)} candidatos com erro > 1 ponto); não usada")
        return None
    return escala


# ------------------------------------------------------------- matriz
def ler_matriz(pdf: Path) -> dict:
    texto = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    matriz: dict[str, dict] = {}
    bloco, atual, competencia = -1, None, None
    for linha in texto.splitlines():
        l = linha.strip()
        m_comp = re.match(r"^Competência de área (\d+)\s*[-–]\s*(.*)$", l)
        m_hab = re.match(r"^H(\d+)\s*[-–]\s*(.*)$", l)
        if m_comp:
            atual = None
            competencia = {"numero": int(m_comp.group(1)), "texto": m_comp.group(2)}
            continue
        if m_hab:
            h = int(m_hab.group(1))
            if h == 1:
                bloco += 1
            area = ORDEM_MATRIZ[bloco]
            atual = {"texto": m_hab.group(2), "competencia": dict(competencia or {})}
            matriz.setdefault(area, {})[f"H{h}"] = atual
            continue
        if not l:
            atual = None
            competencia = competencia if competencia and competencia.get("_fechada") else competencia
            continue
        if atual is not None:
            atual["texto"] += " " + l
        elif competencia is not None and not m_hab and len(competencia["texto"]) < 400 and atual is None:
            competencia["texto"] += " " + l
    for area in matriz.values():
        for hab in area.values():
            hab["texto"] = re.sub(r"\s+", " ", hab["texto"]).strip()
            hab["competencia"]["texto"] = re.sub(r"\s+", " ", hab["competencia"].get("texto", "")).strip()
    faltando = {a: 30 - len(matriz.get(a, {})) for a in ORDEM_MATRIZ if len(matriz.get(a, {})) != 30}
    if faltando:
        sys.exit(f"Matriz de referência incompleta: {faltando}")
    return matriz


# ------------------------------------------------------- associação
INICIO_AREA = {"LC": 0, "CH": 45, "CN": 90, "MT": 135}  # questão 1 de cada área - 1


def posicoes_por_area(itens: list[dict], ano: int = 2017) -> None:
    """Em 2017 o CO_POSICAO conta dentro da área (CH 1-45, não 46-90) e a
    língua estrangeira vem em posições próprias (LC: 1-5 inglês, 6-10
    espanhol, 11-50 as comuns). Converte para o número da questão no caderno,
    como nos outros anos. Se as posições já forem do caderno, nada muda."""
    maior = {}
    for r in itens:
        maior[r["SG_AREA"]] = max(maior.get(r["SG_AREA"], 0), int(r["CO_POSICAO"]))
    # (2009 tem CH em 46-90 também, mas já na ordem do caderno: LC vai até 135)
    if ano <= 2016 and maior.get("CH") == 90 and maior.get("LC", 0) <= 50:
        # Até 2016 o caderno trazia CH (1-45) e CN (46-90) no 1º dia e LC
        # (91-135) e MT no 2º; o ITENS_PROVA usa a ordem de 2017+ (LC 1-45,
        # CH 46-90, CN 91-135). Volta para o número da questão no caderno.
        desloca = {"LC": 90, "CH": -45, "CN": -45, "MT": 0}
        for r in itens:
            r["CO_POSICAO"] = str(int(r["CO_POSICAO"]) + desloca[r["SG_AREA"]])
        return
    if any(maior.get(a, 0) > 50 for a in ("CH", "CN", "MT")):
        return  # posições já são as do caderno
    for r in itens:
        p, area = int(r["CO_POSICAO"]), r["SG_AREA"]
        if area == "LC" and maior["LC"] == 50:
            p = p if p <= 5 else p - 5  # espanhol (6-10) volta a 1-5; comuns 11-50 viram 6-45
        r["CO_POSICAO"] = str(p + INICIO_AREA[area])


def chave_questao(q: dict) -> str:
    return f"{q['numero']}" + (f"-{q['lingua_estrangeira']}" if q.get("lingua_estrangeira") else "")


def sem_escala_do_ano(ano: int, escalas: dict) -> dict:
    """Campo "sem_escala" do arquivo de escala: o porquê de cada área sem escala."""
    motivos = {s: MOTIVO_SEM_ESCALA.format(erro=e) for (a, s), e in sorted(SEM_ESCALA.items())
               if a == ano and s not in escalas}
    return {"sem_escala": motivos} if motivos else {}


def importar(ano: int, refazer_escala: bool = False) -> None:
    ctx = contexto_ssl()
    pasta_cache = CACHE / str(ano) / "microdados"
    itens_csv = extrair_do_zip(ano, rf"ITENS_PROVA_{ano}\.csv$", pasta_cache / f"ITENS_PROVA_{ano}.csv", ctx)
    # 2011: o pacote não traz o PDF da matriz (a mesma desde 2009); fica a já salva
    try:
        matriz_pdf = extrair_do_zip(ano, r"matriz_referencia.*\.pdf$", pasta_cache / "matriz_referencia_enem.pdf", ctx)
    except SystemExit:
        matriz_pdf = None
        print(f"  {ano}: sem PDF da matriz de referência no pacote; mantido {MATRIZ_ARQ}")
    if matriz_pdf:
        # só troca as habilidades; nome, fonte e demais campos do arquivo ficam
        arq = json.loads(MATRIZ_ARQ.read_text(encoding="utf-8"))
        arq["areas"] = ler_matriz(matriz_pdf)
        MATRIZ_ARQ.write_text(json.dumps(arq, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    itens = list(csv.DictReader(itens_csv.open(encoding="latin-1"), delimiter=";"))
    posicoes_por_area(itens, ano)
    por_prova: dict[str, dict[str, dict]] = {}
    VERSOES_DIGITAIS.clear()
    for r in itens:
        versao = (r.get("TP_VERSAO_DIGITAL") or "").strip()  # só LC da aplicação digital (2020)
        if versao:
            VERSOES_DIGITAIS.setdefault(r["CO_PROVA"], {}).setdefault(versao, []).append(r)
            if versao != "0" and r.get("TP_LINGUA") not in LINGUA:
                continue  # comuns da versão com espanhol: no caderno do banco vale a ordem da versão 0
        # 2009 não tem a coluna TP_LINGUA (prova sem língua estrangeira)
        k = r["CO_POSICAO"] + (f"-{LINGUA[r['TP_LINGUA']]}" if r.get("TP_LINGUA") in LINGUA else "")
        por_prova.setdefault(r["CO_PROVA"], {})[k] = r
    for versoes in VERSOES_DIGITAIS.values():
        for linhas in versoes.values():
            linhas.sort(key=lambda r: int(r["CO_POSICAO"]))

    # 1ª passagem: associar provas a códigos; 2ª: escala por área; 3ª: gravar.
    associacoes = []
    for arq in sorted((DADOS / str(ano)).glob("*_D*_CD*.json")):
        if not re.fullmatch(r"(regular|reaplicacao|belem|terceira|segunda|digital)_D\d_CD\d+\.json", arq.name):
            continue  # textos-base e outros arquivos auxiliares
        questoes = json.loads(arq.read_text(encoding="utf-8"))
        associacoes.append((arq, questoes, associar(arq, questoes, por_prova)))

    codigos_area: dict[str, set] = {}
    for _, _, cods in associacoes:
        for sigla, lista in cods.items():
            codigos_area.setdefault(sigla, set()).update(lista)
    participantes = list(csv.DictReader(amostra_participantes(ano, ctx).open(encoding="latin-1"), delimiter=";"))
    destino_escala = DADOS / "oficial" / f"{ano}_escala_notas.json"
    # Escala já gravada: reaproveitada área por área. A estimativa nova depende
    # das provas incluídas (uma prova nova muda os candidatos usados) e pode
    # sair pior; por isso uma área gravada nunca é apagada nem trocada, a não
    # ser com --refazer-escala, e mesmo assim só se a nova der certo.
    gravadas = json.loads(destino_escala.read_text(encoding="utf-8"))["areas"] if destino_escala.exists() else {}
    escalas = dict(gravadas)
    for sigla, cods in sorted(codigos_area.items()):
        if sigla in gravadas and not refazer_escala:
            print(f"escala {sigla} {ano}: reaproveitada de {destino_escala.name}")
            continue
        if (ano, sigla) in SEM_ESCALA and not refazer_escala:
            print(f"escala {sigla} {ano}: não estimada de propósito (ver SEM_ESCALA)")
            continue
        e = estimar_escala(sigla, sorted(cods), por_prova, participantes)
        if e:
            escalas[sigla] = e
            print(f"escala {sigla} {ano}: nota = {e['k']:.2f}·θ + {e['m']:.2f} "
                  f"(validação em {e['n_validacao']} candidatos: erro mediano {e['erro_mediano']}, máx {e['erro_maximo']})")
        elif sigla in gravadas:
            print(f"  escala {sigla}: mantida a gravada (a nova não reproduziu as notas)")
    destino_escala.parent.mkdir(parents=True, exist_ok=True)
    destino_escala.write_text(json.dumps({"ano": ano, "modelo": "TRI 3PL, D=1, EAP, priori N(0,1), 40 pontos em [-4, 4]; nota = k*theta + m",
                                          "areas": escalas, **sem_escala_do_ano(ano, escalas)},
                                         ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # Provas sem candidatos na amostra padrão: busca dirigida no arquivo completo.
    faltam: dict[str, set] = {}
    for _, _, cods in associacoes:
        for sigla, lista in cods.items():
            # menos de 20 candidatos não basta para conferir a escala da prova
            if sum(p.get(f"CO_PROVA_{sigla}") in lista for p in participantes) < 20:
                faltam.setdefault(sigla, set()).update(lista)
    if faltam:
        extra = amostra_dirigida(ano, ctx, faltam)
        participantes += list(csv.DictReader(extra.open(encoding="latin-1"), delimiter=";"))

    conferir_divergencias(associacoes, por_prova, participantes)
    for arq, questoes, cods in associacoes:
        validacao = {}
        for sigla, lista in cods.items():
            if sigla in escalas:
                v = validar_prova(sigla, lista, escalas[sigla], por_prova, participantes)
                validacao[sigla] = v
                ok = v["candidatos"] == 0 or v["acima_de_1_ponto"] <= max(1, 0.005 * v["candidatos"])
                print(f"  {arq.stem} {sigla}: escala conferida em {v['candidatos']} candidatos desta prova"
                      + (f", erro máx {v['erro_maximo']}, acima de 1 ponto: {v['acima_de_1_ponto']}"
                         if v["candidatos"] else " (nenhum na amostra)")
                      + ("" if ok else "  <- ATENÇÃO: escala não reproduz as notas desta prova"))
        gravar(ano, arq, questoes, cods, por_prova, escalas, validacao)


def associar(arq: Path, questoes: list[dict], por_prova: dict) -> dict[str, list[str]]:
    codigos = {}
    for area_nome, sigla in SIGLA.items():
        qs = [q for q in questoes if q["area"] == area_nome]
        if not qs:
            continue
        esperado = {chave_questao(q): ("X" if q["anulada"] else q["gabarito"]) for q in qs}
        candidatos = []
        for cod, linhas in por_prova.items():
            if not linhas or next(iter(linhas.values()))["SG_AREA"] != sigla:
                continue
            acertos = sum(1 for k, g in esperado.items() if k in linhas and linhas[k]["TX_GABARITO"] == g)
            candidatos.append((acertos, cod))
        candidatos.sort(reverse=True)
        n = len(esperado)
        melhor = candidatos[0] if candidatos else (0, None)
        segundo = candidatos[1][0] if len(candidatos) > 1 else 0
        if melhor[0] == n:
            codigos[sigla] = [c for a, c in candidatos if a == n]
        elif melhor[0] == n - 1 and segundo <= n - 5:
            # uma única divergência e nenhum outro código perto: é a prova
            # certa com um gabarito diferente (erro no PDF ou no microdado).
            # A questão fica fora da nota, porque não dá para saber qual vale.
            k = next(k for k, g in esperado.items()
                     if k in por_prova[melhor[1]] and por_prova[melhor[1]][k]["TX_GABARITO"] != g)
            DIVERGENCIAS[(arq.stem, k)] = por_prova[melhor[1]][k]["TX_GABARITO"]
            print(f"  {arq.name} {sigla}: código {melhor[1]} com 1 divergência na questão {k} "
                  f"(gabarito {esperado[k]}, microdado {DIVERGENCIAS[(arq.stem, k)]}): fica fora da nota")
            codigos[sigla] = [melhor[1]]
        else:
            print(f"  {arq.name} {sigla}: nenhum código bate (melhor {melhor[1]}: {melhor[0]}/{n})")
    return codigos


DIVERGENCIAS: dict[tuple[str, str], str] = {}


def conferir_divergencias(associacoes, por_prova, participantes) -> None:
    """Desempata uma divergência de gabarito pelo vetor de gabarito gravado
    para cada candidato (TX_GABARITO_<área>), que é o usado na correção.
    Em 2025 (reaplicação, LC, posição 15) o ITENS_PROVA traz B, mas o vetor
    dos candidatos e o caderno trazem D, e só com D as notas oficiais são
    reproduzidas."""
    for arq, questoes, cods in associacoes:
        for q in questoes:
            k = chave_questao(q)
            if (arq.stem, k) not in DIVERGENCIAS:
                continue
            sigla = next((sg for sg, lista in cods.items() if k in por_prova[lista[0]]), None)
            if not sigla:
                continue
            cod = cods[sigla][0]
            chaves = list(por_prova[cod])
            ordem = sorted((c for c in chaves if c.endswith("-ingles")), key=lambda c: int(c.split("-")[0])) \
                + sorted((c for c in chaves if c.endswith("-espanhol")), key=lambda c: int(c.split("-")[0])) \
                + sorted((c for c in chaves if "-" not in c), key=int)
            i = ordem.index(k)
            votos = Counter(p[f"TX_GABARITO_{sigla}"][i] for p in participantes
                            if p.get(f"CO_PROVA_{sigla}") == cod and len(p.get(f"TX_GABARITO_{sigla}") or "") == len(ordem)
                            and (cod not in VERSOES_DIGITAIS or p.get("TP_LINGUA") == "0"))
            if votos and votos.most_common(1)[0][0] == q["gabarito"]:
                print(f"  {arq.stem} {k}: o vetor de gabarito dos candidatos ({sum(votos.values())}) confirma "
                      f"{q['gabarito']}; o {DIVERGENCIAS[(arq.stem, k)]} do ITENS_PROVA é erro do arquivo de itens")
                por_prova[cod][k]["TX_GABARITO"] = q["gabarito"]
                del DIVERGENCIAS[(arq.stem, k)]


def gravar(ano, arq, questoes, codigos, por_prova, escalas, validacao=None) -> None:
    saida = {"prova": f"{ano}/{arq.stem}", "fonte": URL_MICRODADOS.format(ano=ano),
             "codigos_prova": codigos, "validacao_escala": validacao or {}, "questoes": {}}
    for area_nome, sigla in SIGLA.items():
        if sigla not in codigos:
            continue
        cod = codigos[sigla][0]
        esc = escalas.get(sigla)
        for q in [q for q in questoes if q["area"] == area_nome]:
            r = por_prova[cod][chave_questao(q)]
            b = float(r["NU_PARAM_B"]) if r["NU_PARAM_B"] else None
            saida["questoes"][chave_questao(q)] = {
                "co_item": r["CO_ITEM"],
                "habilidade": f"H{int(r['CO_HABILIDADE'])}" if r["CO_HABILIDADE"] else None,
                "param_a": float(r["NU_PARAM_A"]) if r["NU_PARAM_A"] else None,
                "param_b": b,
                "param_c": float(r["NU_PARAM_C"]) if r["NU_PARAM_C"] else None,
                # nota na escala do ENEM em que a questão está "no meio" (b)
                "nota_equivalente": round(esc["k"] * b + esc["m"]) if (b is not None and esc) else None,
                "descartada_da_nota": r["IN_ITEM_ABAN"] == "1",
                "motivo_descarte": r["TX_MOTIVO_ABAN"] or None,
                # gabarito diferente do publicado no PDF: os parâmetros podem
                # não ser deste item, então a questão não entra na nota
                "gabarito_microdado": DIVERGENCIAS.get((arq.stem, chave_questao(q))),
                "item_adaptado": r.get("IN_ITEM_ADAPTADO") == "1",  # coluna não existe até 2012
            }
    destino = DADOS / "oficial" / f"{ano}_{arq.stem}.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = len(saida["questoes"])
    desc = [k for k, v in saida["questoes"].items() if v["descartada_da_nota"]]
    print(f"{arq.name}: {n}/{len(questoes)} questões associadas; códigos {saida['codigos_prova']}; "
          f"descartadas da nota: {desc} -> {destino.relative_to(RAIZ)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ano", type=int, required=True)
    ap.add_argument("--refazer-escala", action="store_true",
                    help="estima de novo as áreas já gravadas (a gravada fica se a nova falhar)")
    a = ap.parse_args()
    importar(a.ano, a.refazer_escala)


if __name__ == "__main__":
    main()
