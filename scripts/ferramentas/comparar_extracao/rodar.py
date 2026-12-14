"""Roda extrator + estruturador de um diretório de scripts numa saída separada.
uso: rodar.py <dir_scripts> <dir_saida> <ano> <aplicacao> <dia> <caderno>"""
import sys, io, contextlib
from pathlib import Path
scripts, saida = Path(sys.argv[1]), Path(sys.argv[2])
ano, apl, dia, cad = int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
sys.path.insert(0, str(scripts))
import extrair_prova_regular as ex
import estruturar_questoes as es
REAL = Path(__file__).resolve().parents[3]  # raiz do repositório
ex.CACHE = REAL / ".cache" / "enem"
ex.SAIDA = saida
ex.RAIZ = saida.parent
log = io.StringIO()
with contextlib.redirect_stdout(log):
    ex.processar(ano, dia, cad, apl)
    sys.argv = ["x", "--ano", str(ano), "--dia", str(dia), "--caderno", str(cad), "--aplicacao", apl]
    es.main()
(saida / str(ano) / f"{apl}_D{dia}_CD{cad}.log").write_text(log.getvalue())
