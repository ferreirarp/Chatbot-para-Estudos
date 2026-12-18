"""Compara o texto guardado das propostas de redação (data/redacao/propostas/) com o texto da página da prova.

Ferramenta da sessão de correção (18/12/2026). Uso: python3 docs/status/listas/comparar_redacao.py [ano_ini ano_fim]
Para cada proposta: junta tema, instruções, proposta e os textos motivadores que NÃO vieram de imagem
(transcrito_da_imagem falso) e compara com as palavras das páginas `paginas_pdf` do PDF `fonte_pdf`.
- sobra: palavra guardada que não existe na página (erro de digitação, lixo);
- falta: 6+ palavras seguidas da página que não estão em nenhum campo guardado (texto perdido).
  Texto de dentro de imagem transcrita aparece como falta se a transcrição divergir.
"""
import json, re, sys, glob
from pathlib import Path
sys.path.insert(0, "docs/status/listas"); sys.path.insert(0, "scripts")
import pdfplumber
import fontes_cff  # noqa: F401  (2021: fontes sem tabela de letras)
from comparar_pdf import tokens
from comum import baixar, contexto_ssl

RUIDO = re.compile(r"(?i)rascunho|^\d+$|página|caderno|enem\d{4}|redação$")


def campos(d, com_transcritos=True):
    partes = [d.get("tema") or "", d.get("proposta") or ""] + list(d.get("instrucoes") or [])
    for t in d.get("textos_motivadores") or []:
        if t.get("transcrito_da_imagem") and not com_transcritos:
            continue
        partes += list(t.get("texto") or []) + [t.get("fonte") or "", t.get("titulo") or ""]
    return " ".join(p if isinstance(p, str) else json.dumps(p, ensure_ascii=False) for p in partes)


def main():
    a0, a1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1998, 2100)
    ctx = None
    print("id\tsobra\tfalta")
    for f in sorted(glob.glob("data/redacao/propostas/*.json")):
        d = json.load(open(f, encoding="utf-8"))
        if not (a0 <= d["ano"] <= a1):
            continue
        url = d["fonte_pdf"]; pdf = Path(f".cache/enem/{d['ano']}/{url.rsplit('/', 1)[1]}")
        if not pdf.exists():
            ctx = ctx or contexto_ssl(); pdf.parent.mkdir(parents=True, exist_ok=True); baixar(url, pdf, ctx)
        fontes_cff.CORRIGIR_CAIXA = d["ano"] <= 2019
        pal, extra = [], []
        with pdfplumber.open(pdf) as p:
            for n in d["paginas_pdf"]:
                pal += [w["text"] for w in p.pages[n - 1].extract_words()]
            # as instruções podem estar na página seguinte (a do rascunho, em 2025-2026): só para a sobra
            n = max(d["paginas_pdf"])
            if n < len(p.pages):
                extra = [w["text"] for w in p.pages[n].extract_words()]
        guardado = set(tokens(campos(d)))
        texto_pdf = "".join(tokens(" ".join(pal + extra)))
        pset = set(tokens(" ".join(pal + extra)))
        so_texto = [t for t in dict.fromkeys(tokens(campos(d, com_transcritos=False)))]
        sobra = [t for t in so_texto if len(t) >= 3 and t not in pset and t not in texto_pdf]
        faltas, run = [], []
        for w in pal:
            ts = tokens(w)
            if not ts or any(t in guardado for t in ts) or RUIDO.search(w):
                if len(run) >= 6: faltas.append(" ".join(run))
                run = []
            else:
                run.append(w)
        if len(run) >= 6: faltas.append(" ".join(run))
        print(f"{d['id']}\t{' '.join(sobra)[:300]}\t{' || '.join(faltas)[:500]}")


if __name__ == "__main__":
    main()
