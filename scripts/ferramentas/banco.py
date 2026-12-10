import json
def questoes(p):
    for l in open(p):
        if l.startswith('window.BANCO_QUESTOES'):
            return {q['id']:q for q in json.loads(l[l.index('=')+1:].strip().rstrip(';'))}
