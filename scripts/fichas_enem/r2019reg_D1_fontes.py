"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): URLs achadas nas buscas e funções comuns dos lotes.

Cada URL abaixo apareceu num resultado de busca desta sessão (nada montado à mão).
"""
import json
from pathlib import Path

from base import novo

PROVA = "2019_regular_D1_CD1"
RAIZ = Path(__file__).resolve().parents[2]
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2019/primeiro-dia/"

# chave da questão -> final do endereço da resolução da Descomplica
SLUG = {
    "1i": "ao-discutir-sobre-influencia-de-animais-de-estimacao-no-bem-estar-ser-humano-autora-fim/",
    "2i": "ao-abordar-o-assunto-obesidade-em-uma-secao-de-jornal-o-autor/",
    "3i": "cancao-muitas-vezes-e-uma-forma-de-manifestar-sentimentos-e-emocoes-da-vida-cotidiana/",
    "4i": "valores-culturais-de-um-povo-revelam-sua-forma-de-ser-agir-e-pensar-na-concepcao-da-autora/",
    "5i": "no-cartum-o-estudante-faz-uma-pergunta-usando-turn-thing-por/",
    "1e": "nessa-estrofe-o-poeta-e-dramaturgo-espanhol-manuel-machado-reflete-acerca/",
    "2e": "o-texto-aponta-caracteristicas-e-interesses-da-geracao-y-nele-expressao-dejar-su-huella-refere/",
    "3e": "fabula-e-um-genero-de-ampla-divulgacao-frequentemente-revisitado-com-diversos-objetivos/",
    "4e": "gastronomia-e-uma-das-formas-de-expressao-cultural-de-um-povo-nesse-poema-ao-personificar/",
    "5e": "considerando-necessidade-de-assumir-uma-conduta-mais-responsavel-com-o-meio-ambiente-paul-bomini/",
    7: "essa-letra-de-cancao-foi-composta-especialmente-para-uma-campanha-de-combate-violencia-contra/",
    10: "essa-campanha-se-destaca-pela-maneira-como-utiliza-linguagem-para-conscientizar-sociedade-da/",
    14: "viagem-e-ausencia-remetem-um-repertorio-poetico-tradicional-no-poema-voz-lirica-dialoga/",
    19: "sobre-o-compartilhamento-parental-excessivo-em-midias-sociais-o-texto-destaca/",
    21: "escrita-na-decada-de-1960-narrativa-poe-em-evidencia-uma-dramaticidade-centrada-na/",
    24: "todo-genero-apresenta-elementos-constitutivos-que-condicionam-seu-uso-em-sociedade/",
    32: "para-convencer-o-leitor-de-que-o-exercicio-fisico-e-importante-o-autor-usa-estrategia-de-divulgar/",
    33: "reconhecido-pela-linguagem-impressionista-raul-pompeia-desenvolveu-na-prosa-poetica-em-que/",
    35: "preocupacao-excessiva-com-o-peso-corporal-pode-provocar-o-desenvolvimento-de-disturbios/",
    38: "o-exito-e-limitacoes-da-tecnologia-utilizada-na-composicao-conto-evidenciam/",
    39: "8850/",
    43: "o-texto-tem-o-formato-de-uma-carta-de-jogo-e-apresenta-dados-respeito-de-marcelo-gleiser/",
    45: "nesses-versos-ha-uma-exaltacao-ao-sertao-cariri-em-uma-ambientacao-linguisticamente-apoiada/",
    70: "no-texto-o-tratamento-predominante-na-midia-sobre-relacao-entre-saude-e-corpo/",
}

# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {
    "1i": "https://plataformaassaad.com.br/?p=12087", "2i": "https://plataformaassaad.com.br/?p=12089",
    "3i": "https://plataformaassaad.com.br/?p=12091", "4i": "https://plataformaassaad.com.br/?p=12093",
    "5i": "https://plataformaassaad.com.br/?p=12095",
    "1e": "https://plataformaassaad.com.br/questao-001-caderno-azul-do-enem-2019-dia-1-espanhol/",
    "2e": "https://plataformaassaad.com.br/?p=12103", "3e": "https://plataformaassaad.com.br/?p=12105",
    "4e": "https://plataformaassaad.com.br/?p=12107", "5e": "https://plataformaassaad.com.br/?p=12109",
}

# outras resoluções que a busca mostrou para uma questão específica
OUTRAS = {
    "5e": [("agatha5e", "El Hombre Electrónico: resolução comentada (Projeto Agatha Edu)",
            "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-visual/01-enem-2019-el-hombre-electronico.php")],
}


def _rotulo(k):
    if isinstance(k, str):
        lingua = "inglês" if k.endswith("i") else "espanhol"
        return f"questão {k[:-1]} de {lingua}"
    return f"questão {k}"


def registrar():
    for k, s in SLUG.items():
        novo(f"desc{k}", f"Resolução da {_rotulo(k)} do 1º dia do ENEM 2019 (Descomplica)", DESC + s, "comentario")
    for k, u in ASS.items():
        novo(f"ass{k}", f"{_rotulo(k).capitalize()} do ENEM 2019: resolução comentada (Plataforma Assaad)", u, "comentario")
    for lista in OUTRAS.values():
        for chave, titulo, url in lista:
            novo(chave, titulo, url, "comentario")


def fontes(k):
    """URLs consultadas para a questão k (só as que apareceram nas buscas)."""
    us = []
    if k in SLUG:
        us.append(DESC + SLUG[k])
    if k in ASS:
        us.append(ASS[k])
    us += [u for _, _, u in OUTRAS.get(k, [])]
    return tuple(us)


def _banco():
    s = (RAIZ / "data/banco_questoes.js").read_text()
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    return {q["id"]: q for q in json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]}


_B = None
AREA = {"LC": "Linguagens", "CH": "Ciências Humanas"}


def inep(k):
    """Linha '**Dados do INEP:**' montada a partir do banco (habilidade e dificuldade da questão)."""
    global _B
    if _B is None:
        _B = _banco()
    if isinstance(k, str):
        qid = f"2019-regular-D1-CD1-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    else:
        qid = f"2019-regular-D1-CD1-Q{k:03d}"
    q = _B[qid]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    area, hab = (h.get("chave") or " ").split(" ", 1)
    partes = [f"habilidade {hab} de {AREA.get(area, area)}"] if h.get("chave") else []
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""
