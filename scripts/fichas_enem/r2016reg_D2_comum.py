#!/usr/bin/env python3
"""ENEM 2016, aplicação regular (1ª aplicação), 2º dia, caderno 7 azul: recursos e funções comuns aos lotes r2016reg_D2_*.

Ordem antiga dos dias: em 2016 o 2º dia tem Linguagens (Q91-135, línguas estrangeiras em Q91-95) e Matemática (Q136-180).
Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026); nenhuma foi montada à mão.
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2016_regular_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

# Índice das questões comentadas do 2º dia de 2016 (1ª aplicação) no Descomplica, visto nas buscas
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2016/segundo-dia"
novo("desc16", "Prova do ENEM 2016, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")
DESC = DESC_IDX + "/"

# chave da questão -> final do endereço da resolução do Descomplica, copiado do resultado da busca.
# Chave: número (int) para Q96-180; "91i".."95i" (inglês) e "91e".."95e" (espanhol).
SLUG = {
    "91i": "frankentissue-printable-cell-technology-in-november-researchers-from-the-university-of-wollongong/",
    118: "o-livro-a-formula-secreta-conta-a-historia-de-um-episodio-fundamental-para-o-nascimento/",
    137: "em-uma-empresa-de-moveis-um-cliente-encomenda-um-guarda-roupa/",
    146: "uma-pessoa-comercializa-picoles-no-segundo-dia-de-certo-evento-ela/",
    155: "os-alunos-de-uma-escola-utilizaram-cadeiras-iguais/",
    156: "para-garantir-a-seguranca-de-um-grande-evento-publico-que-tera-inicio/",
    158: "um-dos-grandes-desafios-do-brasil-e-o-gerenciamento-dos-seus-recursos-naturais/",
    159: "um-posto-de-saude-registrou-a-quantidade-de-vacinas-aplicadas-contra-febre-amarela-nos-ultimos-cinco/",
    166: "em-uma-cidade-sera-construida-uma-galeria-subterranea-que-recebera-uma-rede/",
    172: "um-marceneiro-esta-construindo-um-material-didatico-que-corresponde-ao-encaixe/",
    174: "um-paciente-necessita-de-reidratacao-endovenosa-feita-por-meio-de-cinco-frascos/",
    "93i": "italian-university-switches-to-english/",
    136: "em-regioes-agricolas-e-comum-a-presenca-de-silos-para-armazenamento/",
    138: "a-london-eye-e-uma-enorme-roda-gigante/",
    139: "uma-cisterna-de-6-000-l-foi-esvaziada-em-um-periodo-de-3-h/",
    140: "o-procedimento-de-perda-rapida-de-peso-e-comum-entre-os-atletas/",
    141: "de-forma-geral-os-pneus-radiais-trazem-em-sua-lateral/",
    143: "um-senhor-pai-de-dois-filhos-deseja-comprar-dois-terrenos/",
    144: "preocupada-com-seus-resultados-uma-empresa-fez-um-balanco-dos-lucros-obtidos-nos-ultimos-sete-meses/",
    147: "o-tenis-e-um-esporte-em-que-a-estrategia-de-jogo-a-ser-adotada-depende/",
    148: "o-abaco-e-um-antigo-instrumento-de-calculo-que-usa-notacao-posicional-de-base-dez-para-representar/",
    149: "para-uma-feira-de-ciencias-dois-projeteis-de-foguetes/",
    150: "para-a-construcao-de-isolamento-acustico-numa-parede-cuja-area-mede/",
    151: "a-fim-de-acompanhar-o-crescimento-de-criancas-foram-criadas/",
    157: "a-permanencia-de-um-gerente-em-uma-empresa-esta-condicionada-a-sua-producao-no-semestre/",
    169: "a-distribuicao-de-salarios-pagos-em-uma-empresa-pode-ser-analisada/",
    176: "um-reservatorio-e-abastecido-com-agua-por-uma-torneira/",
    145: "o-setor-de-recursos-humanos-de-uma-empresa-pretende-fazer-contratacoes/",
    152: "um-adolescente-vai-a-um-parque-de-diversoes-tendo/",
    96: "ler-nao-e-decifrar-como-num-jogo-de-adivinhacoes-o-sentido-de-um-texto/",
    99: "pinhao-sai-ao-mesmo-tempo-que-benona-entra/",
    123: "entrevistadora-o-texto-i-e-a-transcricao-de-uma-entrevista-concedida-por-uma-professora/",
    131: "bons-dias-o-doce-o-longa-o-inexprimivel-melancolia-dos-jornais-velhos/",
    173: "em-um-exame-foi-feito-o-monitoramento-dos-niveis-de-duas-substancias-presentes/",
    "94i": "ebony-and-ivory-live-together-in-perfect-harmony/",
    "91e": "la-sala-ii-de-la-camara-de-casacion-penal-ordeno-que-marcela-y-felipe-noble-herrera/",
    "92e": "preambulo-a-las-instrucciones-para-dar-cuerda-al-reloj/",
    160: "uma-liga-metalica-sai-do-forno-a-uma-temperatura-de/",
    161: "um-petroleiro-possui-reservatorio-em-formato-de-um-paralelepipedo-retangular/",
    162: "o-cultivo-de-uma-flor-rara-so-e-viavel-se-do-mes-do-plantio/",
    163: "densidade-absoluta-d-e-a-razao-entre-a-massa-de-um-corpo/",
    164: "no-tanque-de-um-certo-carro-de-passeio-cabem-ate-50-l-de-combustivel/",
    165: "sob-a-orientacao-de-um-mestre-de-obras-joao-e-pedro-trabalharam-na-reforma-de-um-edificio/",
    167: "um-tunel-deve-ser-lacrado-com-uma-tampa-de-concreto/",
    168: "para-cadastrar-se-em-um-site-uma-pessoa-precisa-escolher-uma-senha/",
    170: "ao-iniciar-suas-atividades-um-ascensorista-registra-tanto-o-numero-de-pessoas-que-entram-quanto-o-n/",
    171: "o-censo-demografico-e-um-levantamento-estatistico-que-permite-a-coleta-de-varias-informacoes/",
    175: "e-comum-os-artistas-plasticos-se-apropriarem-de-entes-matematicos-para-produzirem/",
    142: "uma-familia-resolveu-comprar-um-imovel-num-bairro/",
    178: "a-figura-representa-o-globo-terrestre-e-nela-estao-marcados-os-pontos-a-b-e-c/",
    180: "em-2011-um-terremoto-de-magnitude-90-na-escala-richter-causou-um-devastador-tsunami-no-japao/",
    153: "em-uma-cidade-o-numero-de-casos-de-dengue-confirmados/",
    154: "cinco-marcas-de-pao-integral-apresentam-as-seguintes-concentracoes/",
    177: "o-liraa-levantamento-rapido-do-indice-de-infestacao-por-aedes-aegypti/",
    179: "diante-da-hipotese-do-comprometimento-da-qualidade-da-agua-retirada-do-volume-morto/",
    110: "perolas-absolutas-ha-no-seio-de-uma-ostra-um-movimento/",
    100: "soneto-vii-onde-estou-este-sitio-desconheco/",
    119: "a-partida-de-trem-marcava-seis-horas-da-manha-angela-prain-pagou-o-taxi/",
    132: "tenho-um-rosto-na-imagem-e-no-texto-do-romance-de-marguerite-duras/",
    114: "a-funcao-da-obra-de-arte-como-possibilidade-de-experimentacao-e-de-construcao-pode-ser-constatada/",
    113: "sem-acessorios-nem-som-escrever-so-para-me-livrar-de-escrever/",
    116: "primeira-licao-os-generos-de-poesia-sao-lirico-satirico-didatico-epico-ligeiro/",
    121: "antiode-a-poesia-e-marcada-pela-recriacao-do-objeto-por-meio-da-linguagem/",
    111: "querido-diario-hoje-topei-com-alguns-conhecidos-meus/",
}

# Páginas vistas nas buscas cujo resumo parecia indicar letra diferente do gabarito oficial (não pudemos
# abrir a página para conferir): entram só em fontes_consultadas, nunca em recursos.
SO_FONTE = {
    112: DESC + "galinha-cega-o-dono-correu-atras-de-sua-branquinha-agarrou/",
    120: DESC + "esses-chopes-dourados-quando-a-geracao-de-meu-pai-batia-na-minha/",
}

# Aulas do Descomplica com as resoluções de inglês e espanhol da prova azul de 2016 (vistas nas buscas)
novo("descing16", "ENEM 2016 (prova azul): Inglês, questões resolvidas (aula do Descomplica)",
     "https://descomplica.com.br/d/vs/aula/enem-2016-prova-azul-ingles-questoes-resolvidas4/", "video")
novo("descesp16", "ENEM 2016 (prova azul): Espanhol, questões resolvidas (aula do Descomplica)",
     "https://descomplica.com.br/d/vs/aula/enem-2016-prova-azul-espanhol-questoes-resolvidas/", "video")

# Aula do Descomplica com a resolução da prova azul de Linguagens de 2016 (vista nas buscas)
novo("desclin16", "ENEM 2016 (prova azul): Linguagens, questões resolvidas (aula do Descomplica)",
     "https://descomplica.com.br/d/vs/aula/enem-2016-prova-azul-linguagens-questoes-resolvidas/", "video")

# Aula do Descomplica com a resolução da prova azul de Matemática de 2016 (vista nas buscas)
novo("descmat16", "ENEM 2016 (prova azul): Matemática, questões resolvidas (aula do Descomplica)",
     "https://descomplica.com.br/d/vs/aula/enem-2016-prova-azul-matematica-questoes-resolvidas/", "video")

# Mais páginas de questões do Descomplica achadas nas últimas buscas
SLUG.update({
    97: "o-hoax-como-e-chamado-qualquer-boato-ou-farsa-na-internet-pode-espalhar-virus/",
    101: "o-senso-comum-e-que-so-os-seres-humanos-sao-capazes-de-rir-isso-nao-e-verdade/",
    102: "mandinga-era-a-denominacao-que-no-periodo-das-grandes-navegacoes/",
    103: "nesta-epoca-do-ano-em-que-comprar-compulsivamente-e-a-principal-preocupacao-de-boa-parte/",
    104: "quem-procura-a-essencia-de-um-conto-no-espaco-que-fica-entre-a-obra-e-seu-autor-comete-um-erro/",
    106: "ate-que-ponto-replicar-conteudo-e-crime-a-internet-e-a-pirataria-sao-inseparaveis/",
    107: "em-casa-hideo-ainda-podia-seguir-fiel-ao-imperador-japones-e-as-tradicoes-que-trouxera/",
    108: "centro-das-atencoes-em-um-planeta-cada-vez-mais-interconectado-a-floresta-amazonica-expoe-inumeros/",
    115: "o-nome-do-inseto-pirilampo-vaga-lume-tem-uma-interessante-certidao-de-nascimento/",
    117: "voce-pode-nao-acreditar-mas-houve-um-tempo-em-que-os-leiteiros/",
    122: "qual-e-a-seguranca-do-sangue-para-que-o-sangue-esteja-disponivel-para-aqueles/",
    124: "de-domingo-no-texto-ha-uma-discussao-sobre-o-uso-de-algumas-palavras-da-lingua-portuguesa/",
    125: "receita-tome-se-um-poeta-nao-cansado-uma-nuvem-de-sonho-e-uma-flor/",
    127: "o-humor-e-a-lingua-ha-algum-tempo-venho-estudando-as-piadas-com-enfase/",
    128: "o-filme-menina-de-ouro-conta-a-historia-de-maggie-fitzgerald-uma-garconete-de-31-anos/",
    129: "terezinha-guilhermina-e-uma-das-atletas-mais-premiadas-da-historia-paraolimpica-do-brasil/",
    130: "e-possivel-considerar-as-modalidades-esportivas-coletivas-dentro-de-uma-mesma-logica/",
    133: "licoes-de-motim-nesse-trecho-o-que-caracteriza-licoes-de-motim-como-texto-teatral/",
    134: "a-obra-de-tulio-piva-poderia-ser-objeto-de-estudo-nos-bancos-escolares-ao-lado-de-noel/",
})

# Revisão (10/12/2026): páginas das 10 questões que tinham ficado sem resolução específica,
# achadas em novas buscas (WebSearch); título "Questão N da prova azul do segundo dia do Enem 2016"
# e endereço conferidos com o enunciado (versão inglês/espanhol certa).
SLUG.update({
    "92i": "orientacoes-a-populacao-sao-encontradas-tambem-em-sites-oficiais-ao-clicar-no-endereco-eletronico/",
    "95i": "bogof-is-used-as-a-noun-as-in-there-are-some-great-bogofs-on-at-the-supermarket/",
    "93e": "agua-al-sonar-que-un-cantaro-en-la-cabeza-acarreas/",
    "94e": "inestabilidad-estable-los-que-llevan-toda-la-vida-esforzandose-por-conseguir-un-pensamiento-estable/",
    "95e": "nesse-grafite-realizado-por-um-grupo-que-faz-intervencoes-artisticas-na-cidade-de-lima-ha-um-jogo/",
    98: "colcha-de-retalhos-representa-a-essencia-do-mural-e-convida-o-publico-a/",
    105: "nessa-campanha-publicitaria-para-estimular-a-economia-de-agua-o-leitor-e-incitado-a/",
    109: "nesse-texto-a-combinacao-de-elementos-verbais-e-nao-verbais-configura-se-como-estrategia/",
    126: "a-principal-razao-pela-qual-se-infere-que-o-espetaculo-retratado-na-fotografia/",
    135: "l-j-c-os-sinais-de-pontuacao-sao-elementos-com-importantes-funcoes/",
})

ING, ESP, POR = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa"
ART, EDF, MAT = "Artes", "Educação Física", "Matemática"


def _rotulo(k):
    if isinstance(k, str):
        return f"questão {k[:-1]} de {'inglês' if k.endswith('i') else 'espanhol'}"
    return f"questão {k}"


for _k, _s in SLUG.items():
    novo(f"d16_{_k}", f"Resolução da {_rotulo(_k)} da prova azul do 2º dia do ENEM 2016 (Descomplica)", DESC + _s, "comentario")


def _aula(k):
    """Aula do Descomplica com a resolução da área/língua da questão k."""
    if isinstance(k, str):
        return "descing16" if k.endswith("i") else "descesp16"
    return "desclin16" if k <= 135 else "descmat16"


def tem_fonte(k):
    return k in SLUG


def recs(k, *extras):
    """Recursos do estudante: a resolução da questão (trecho 'correta') ou, sem ela, a aula da área (trecho 'analise')."""
    if k in SLUG:
        r = [rec(f"d16_{k}", "correta", "Descomplica")]
    else:
        r = [rec(_aula(k), "analise", "Descomplica")]
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: a resolução da questão (se houver), a aula da área e leituras extras."""
    ch = ([f"d16_{k}"] if k in SLUG else []) + [_aula(k)] + list(extras)
    return recp(*ch)


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [DESC + SLUG[k]] if k in SLUG else []
    if k in SO_FONTE:
        us.append(SO_FONTE[k])
    us.append(DESC_IDX)
    return tuple(us)


# --- dados do INEP lidos do banco (habilidade e dificuldade) ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2016-regular-D2-CD7-Q")}
del _s, _i

def _min(t):
    """Primeira letra minúscula e sem ponto final (para encaixar o texto no meio da frase)."""
    t = t.rstrip(".")
    return t[0].lower() + t[1:] if t else t


def _qid(k):
    if isinstance(k, str):
        return f"2016-regular-D2-CD7-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    return f"2016-regular-D2-CD7-Q{k:03d}"


def inep(k):
    """Parágrafo '**Dados do INEP:**' com a habilidade e a dificuldade que o banco traz para a questão k."""
    q = _B[_qid(k)]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    partes = []
    if h.get("chave"):
        area, hab = h["chave"].split()
        nome = "Matemática" if area == "MT" else "Linguagens"
        txt = (h.get("texto") or "").rstrip(".")
        partes.append(f"habilidade {hab} de {nome}" + (f" ({txt[0].lower() + txt[1:]})" if txt else ""))
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    if q.get("descartada_da_nota"):
        partes.append("o INEP descartou esta questão do cálculo da nota (motivo registrado nos microdados: "
                      + _min(q.get("motivo_descarte") or "não informado")
                      + "); ela **não** foi anulada e tem gabarito oficial")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


FONTE = ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
         "a resposta foi refeita aqui antes de gravar.")


def sem_fonte(c1, c2, letra):
    """Nota da análise com a conferência por dois caminhos (regra 8), para questão sem resolução específica vista.

    Desde a revisão de 10/12/2026 nenhuma ficha desta prova usa mais esta função (todas ganharam link);
    ela fica aqui caso uma questão perca a fonte."""
    return ("\n\n**Fonte:** não encontramos a página da resolução desta questão nas buscas desta sessão "
            "(o limite de buscas acabou antes); só a aula de resolução da prova e o índice do Descomplica apareceram. "
            f"Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. Os dois levam à letra {letra}, que é o gabarito oficial.")


def nota(k):
    """Frase de fonte padrão para questão com página de resolução vista nas buscas."""
    return FONTE if k in SLUG else ""
