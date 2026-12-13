#!/usr/bin/env python3
"""Recorta, da página do PDF, a imagem de cada texto motivador marcado como
visual (gráfico, infográfico, tirinha, foto) nas propostas conferidas.

Lê data/redacao/propostas/<id>.json e grava data/redacao/img/<id>_texto<N>.png
(N = número romano do texto), guardando o caminho no campo "imagem" do texto.

Uso: python scripts/redacao/recortar.py [id ...]
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent))
from comum import RAIZ  # noqa: E402
from fontes import caminho  # noqa: E402

PROPOSTAS = RAIZ / "data" / "redacao" / "propostas"
IMG = RAIZ / "data" / "redacao" / "img"
DPI = 150  # um pouco mais nítido que a página inteira: gráficos têm letra miúda


def recortar(pid: str) -> None:
    arq = PROPOSTAS / f"{pid}.json"
    d = json.loads(arq.read_text(encoding="utf-8"))
    for t in d["textos_motivadores"]:
        r = t.get("regiao")
        if not t.get("visual") or not r:
            continue
        pagina = d["paginas_pdf"][r["pagina"] - 1]
        escala = DPI / 72  # pontos do PDF -> pixels
        destino = IMG / f"{pid}_texto{t['numero']}"
        subprocess.run([
            "pdftoppm", "-png", "-r", str(DPI), "-f", str(pagina), "-l", str(pagina), "-singlefile",
            "-x", str(int(r["x0"] * escala)), "-y", str(int(r["top"] * escala)),
            "-W", str(int((r["x1"] - r["x0"]) * escala)), "-H", str(int((r["bottom"] - r["top"]) * escala)),
            str(caminho(pid)), str(destino)], check=True)
        t["imagem"] = f"data/redacao/img/{destino.name}.png"
    arq.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(pid, [t["numero"] for t in d["textos_motivadores"] if t.get("imagem")])


if __name__ == "__main__":
    for pid in sys.argv[1:] or sorted(p.stem for p in PROPOSTAS.glob("*.json")):
        recortar(pid)
