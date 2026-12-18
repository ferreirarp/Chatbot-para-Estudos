"""Auditoria (só leitura) dos comentários de redação em data/redacao/comentarios/.

Uso:
    python3 scripts/fichas_enem/auditar_redacao.py            # checa tudo, sem rede
    python3 scripts/fichas_enem/auditar_redacao.py --links    # também testa os links

Grava o relatório em docs/status/revisao_auditoria/redacao.md. Não altera nenhum comentário.

O que confere em cada comentário:
- campos do formato de docs/redacao.md (seção 5) presentes e não vazios;
- palavras-chave que não aparecem no tema (pode ser legítimo, mas vale olhar);
- repertório sem fonte ou sem link https, e link repetido no mesmo tema;
- intervenção sem algum dos 5 elementos marcados: (agente) (ação) (meio) (finalidade) (detalhamento);
- recados internos de trabalho em texto que o aluno ou o professor veem;
- com --links: link que não responde 2xx/3xx. Atenção: a rede das sessões na nuvem bloqueia
  vários desses sites (planalto, ibge, senado...); erro de conexão ali NÃO quer dizer link quebrado.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
COMENT = RAIZ / "data/redacao/comentarios"
PROPOSTAS = RAIZ / "data/redacao/propostas"
SAIDA = RAIZ / "docs/status/revisao_auditoria/redacao.md"

ELEMENTOS = ["agente", "ação", "meio", "finalidade", "detalhamento"]
# Palavras que denunciam recado de bastidor (não deveriam estar em texto que alguém lê na página)
BASTIDOR = re.compile(r"\b((?i:sessão|subagente|limite de buscas|não verificad|conferir depois|"
                      r"busca na web|websearch|firecrawl|claude)|TODO|FIXME)\b")


def normal(t):
    """Minúsculas e sem acento, para comparar palavras sem se importar com grafia."""
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def textos(c):
    """Todo texto visível do comentário, para procurar recados internos."""
    e = c.get("estudante", {})
    yield e.get("entender_o_tema", "")
    yield from e.get("palavras_chave", [])
    yield from e.get("tangenciamento", [])
    for r in e.get("repertorios", []):
        yield r.get("ideia", "")
        yield r.get("fonte", "")
    yield e.get("intervencao", "")
    yield from c.get("professor", [])


def testar_link(url):
    """Devolve o código HTTP (ou o erro). Usa urllib com um navegador genérico como identidade."""
    import urllib.request
    import ssl
    ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt") if Path("/root/.ccr/ca-bundle.crt").exists() else None
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            return r.status
    except Exception as ex:  # noqa: BLE001 - qualquer falha vira texto no relatório
        return getattr(ex, "code", None) or type(ex).__name__


def auditar(com_links):
    linhas, total = [], 0
    for arq in sorted(COMENT.glob("*.json")):
        c = json.loads(arq.read_text(encoding="utf-8"))
        prop = json.loads((PROPOSTAS / arq.name).read_text(encoding="utf-8"))
        tema = prop["tema"]
        e = c.get("estudante", {})
        achados = []
        for campo in ("entender_o_tema", "palavras_chave", "tangenciamento", "repertorios", "intervencao"):
            if not e.get(campo):
                achados.append(f"campo vazio: estudante.{campo}")
        if not c.get("professor"):
            achados.append("campo vazio: professor")
        for p in e.get("palavras_chave", []):
            # compara só a parte antes de parênteses ("Sistema Único de Saúde (SUS)")
            base = normal(re.sub(r"\s*\(.*?\)", "", p)).strip()
            if base and base not in normal(tema):
                achados.append(f"palavra-chave fora do tema: “{p}”")
        urls = []
        for i, r in enumerate(e.get("repertorios", []), 1):
            if not r.get("fonte"):
                achados.append(f"repertório {i} sem fonte")
            u = r.get("url", "")
            if not u.startswith("https://"):
                achados.append(f"repertório {i} sem link https: {u or '(vazio)'}")
            urls.append(u)
            if com_links and u:
                cod = testar_link(u)
                if not (isinstance(cod, int) and 200 <= cod < 400):
                    achados.append(f"repertório {i} link não respondeu ({cod}): {u}")
        for u in {u for u in urls if urls.count(u) > 1}:
            achados.append(f"link repetido: {u}")
        interv = normal(e.get("intervencao", ""))
        for el in ELEMENTOS:
            if f"({normal(el)})" not in interv:
                achados.append(f"intervenção sem o elemento marcado ({el})")
        for t in textos(c):
            m = BASTIDOR.search(t)
            if m:
                achados.append(f"possível recado interno (“{m.group(0)}”): {t[:90]}…")
        if c.get("revisado") is not False:
            achados.append(f"revisado = {c.get('revisado')!r} (esperado false até a professora revisar)")
        total += len(achados)
        linhas.append(f"## {arq.stem} — {tema}\n")
        linhas += [f"- {a}" for a in achados] or ["- ok"]
        linhas.append("")
    cab = [
        "# Auditoria dos comentários de redação",
        "",
        "Gerado por `python3 scripts/fichas_enem/auditar_redacao.py"
        + (" --links" if com_links else "") + "` (só leitura).",
        f"Comentários: {len(list(COMENT.glob('*.json')))}; apontamentos: {total}.",
        "",
    ]
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text("\n".join(cab + linhas) + "\n", encoding="utf-8")
    print(f"{total} apontamentos -> {SAIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    auditar("--links" in sys.argv)
