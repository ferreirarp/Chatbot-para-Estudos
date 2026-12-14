#!/bin/bash
# Roda rodar.py em todas as provas de provas.txt (4 em paralelo; ~35 min).
# uso: todas.sh <dir_scripts> <dir_saida>
S=$(cd "$(dirname "$0")" && pwd)
cat "$S/provas.txt" | xargs -P 4 -L 1 bash -c 'python3 '"$S"'/rodar.py '"$1"' '"$2"' "$0" "$1" "$2" "$3" || echo FALHOU "$0 $1 $2 $3"'
