#!/usr/bin/env python3
"""ENEM 2015, aplicação regular, 2º dia, caderno 7 azul: recursos e funções comuns aos lotes r2015reg_D2_*.

Ordem antiga dos dias: em 2015 o 2º dia tem Linguagens (Q91-135, línguas estrangeiras em Q91-95) e Matemática (Q136-180).
Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026); nenhuma foi montada à mão.
As páginas da Plataforma Assaad não puderam ser abertas (o proxy bloqueia o site): entram como recurso do professor
e em fontes_consultadas, a partir do título e do resumo vistos na busca.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2015_regular_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

# Índice das questões comentadas do 2º dia de 2015 no Descomplica (visto nas buscas)
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2015/segundo-dia/"
novo("desc15", "Prova do ENEM 2015, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")
DESC = DESC_IDX

# chave da questão -> final do endereço da resolução do Descomplica, copiado do resultado da busca.
# Chave: número (int) para Q96-180; "91i".."95i" (inglês) e "91e".."95e" (espanhol).
SLUG = {
    '91e': 'nesse-poema-de-nicolas-guillen-no-qual-o-poeta-reflete-sobre-o-plantio-da-cana-de-acucar/',
    '91i': 'producoes-artistico-culturais-revelam-visoes-de-mundo-proprias-de-um-grupo-social/',
    '92e': 'en-el-dia-del-amor-no-a-la-violencia-contra-la-mujer/',
    '92i': 'na-tira-da-serie-for-better-or-for-worse-a-comunicacao-entre-as-personagens/',
    '93e': 'a-acessibilidade-e-um-tema-de-relevancia-tanto-na-esfera-publica-quanto-na-esfera-privada/',
    '93i': 'why-am-i-compelled-to-write-because-the-writing-saves-me-from/',
    '94e': 'el-lago-atitlan-esta-situado-en-el-centro-de-america-en-guatemala-su-belleza-es-extraordinaria/',
    '94i': 'how-fake-images-change-our-memory-and-behaviour/',
    '95e': 'los-guionistas-estadounidenses-introducen-cada-vez-mas-el-espanol-en-sus-dialogos/',
    '95i': 'as-instituicoes-publicas-fazem-uso-de-avisos-como-instrumento-de-comunicacao-com-o-cidadao/',
    96: 'dia-do-musico-do-professor-da-secretaria-do-veterinario-muitas-sao-as-datas-comemoradas/',
    97: 'o-rap-palavra-formada-pelas-iniciais-de-rhythm-and-poetry-ritmo-e-poesia/',
    98: 'primeiro-surgiu-o-homem-nu-de-cabeca-baixa-deus-veio-num-raio/',
    99: 'a-poesia-de-cecilia-meireles-revela-concepcoes-sobre-o-homem-em-seu-aspecto-existencial/',
    100: 'o-texto-essa-pequena-registra-a-expressao-subjetiva-do-enunciador-trabalhada-em-uma-linguagem/',
    101: 'o-trecho-da-cancao-de-toquinho-e-vinicius-de-moraes-apresenta-marcas-do-genero-textu/',
    102: '14-coisas-que-voce-nao-deve-jogar-na-privada/',
    103: 'embalagens-usadas-e-residuos-devem-ser-descartados-adequadamente/',
    104: 'trabalhando-com-recursos-formais-inspirados-no-concretismo-o-poema-atinge/',
    105: 'a-emergencia-da-sociedade-da-informacao-esta-associada-a-um-conjunto-de-profundas/',
    106: 'embora-particularidades-na-producao-mediada-pela-tecnologia-aproximem-a-escrita-da-oralidade/',
    107: 'publicado-em-1904-o-poema-a-patria-harmoniza-se-com-um-projeto-ideologico-em-construcao/',
    108: 'o-surrealismo-configurou-se-como-uma-das-vanguardas-artisticas-europeias-do-inicio/',
    109: 'a-cancao-yao-foi-composta-na-decada-de-1930-por-pixinguinha-em-parceria/',
    110: 'as-formas-plasticas-nas-producoes-africanas-conduziram-artistas-modernos-do-inicio-do-seculo-xx/',
    111: 'ao-se-apossarem-do-novo-territorio-os-europeus-ignoraram-um-universo/',
    112: 'na-exposicao-a-artista-esta-presente-no-moma-em-nova-iorque/',
    113: 'texto-i-um-ato-de-criatividade-pode-contudo-gerar-um-modelo-produtivo/',
    114: 'rede-social-pode-prever-desempenho-profissional-diz-pesquisa/',
    115: 'as-narrativas-indigenas-se-sustentam-e-se-perpetuam-por-uma-tradicao-de-transmissao/',
    116: 'as-marcas-da-variedade-regional-registradas-pelos-compositores-de-assum-preto/',
    117: 'o-relatorio-traz-a-assinatura-de-graciliano-ramos-na-epoca-prefeito-de-palmeira-dos-indios/',
    118: 'nas-pecas-publicitarias-varios-recursos-verbais-e-nao-verbais-sao-usados-com-o-objetivo/',
    119: 'a-reflexao-acerca-do-fazer-poetico-e-um-dos-mais-marcantes-atributos-da-producao/',
    120: 'palavras-jogadas-fora-quando-crianca-convivia-no-interior-de-sao-paulo-com-o-curioso-verbo-pinchar/',
    121: 'poesia-quentinha-projeto-literario-publica-poemas-em-sacos-de-pao-na-capital-mineira/',
    122: 'no-ano-de-1985-aconteceu-um-acidente-muito-grave-em-angra-dos-reis-no-rio-de-janeiro/',
    123: 'azeite-de-oliva-e-oleo-de-linhaca-uma-dupla-imbativel-rico-em-gorduras-do-bem/',
    124: 'obesidade-causa-doenca-a-obesidade-tornou-se-uma-epidemia-global-segundo-a-organizacao-mundial/',
    125: 'posso-mandar-por-e-mail-atualmente-e-comum-disparar-curriculos-na-interent/',
    126: 'o-contexto-historico-e-literario-do-periodo-barroco-arcade-fundamenta-o-poema-casa-dos-contos/',
    127: 'um-dia-meu-pai-tomou-me-pela-mao-minha-mae-beijou-me-a-testa/',
    128: 'joao-antonio-de-barros-jota-barros-nasceu-aos-24-de-junho-de-1935-em-gloria-de-goita/',
    129: 'situado-na-vigencia-do-regime-militar-que-governou-o-brasil-na-decada-de-1970/',
    130: 'tudo-era-harmonioso-solido-verdadeiro-no-principio-as-mulheres-principalmente-as-mortas/',
    131: 'lucian-freud-e-como-ele-proprio-gosta-de-relembrar-as-pessoas-um-biologo/',
    132: 'a-rapidez-e-destacada-como-uma-das-qualidades-do-servico-anunciado-funcionando-como-estrategia/',
    133: 'riscar-o-chao-para-sair-pulando-e-uma-brincadeira-que-vem-dos-tempos-do-imperio-romano/',
    134: 'em-junho-de-1913-embarquei-para-a-europa-a-fim-de-me-tratar-num-sanatorio-suico/',
    135: 'por-que-as-formigas-nao-morrem-quando-postas-em-forno-de-micro-ondas/',
    136: 'um-investidor-inicia-um-dia-com-x-acoes-de-uma-empresa/',
    137: 'o-tampo-de-vidro-de-uma-mesa-quebrou-se-e-devera-ser-substituido-por-outro-que-tenha-a-forma-de-circ/',
    138: 'atualmente-existem-diversas-locadoras-de-veiculos-permitindo-uma-concorrencia-saudavel-para-o-merca/',
    139: 'no-contexto-da-matematica-recreativa-utilizando-diversos-materiais-didaticos-para-motivar-seus-alun/',
    140: 'uma-pesquisa-de-mercado-foi-realizada-entre-os-consumidores-das-classes-sociais-a-b-c/',
    141: 'uma-fabrica-de-sorvetes-utiliza-embalagens-plasticas-no-formato-de-paralelepipedo-retangular-reto/',
    142: 'em-uma-central-de-atendimento-cem-pessoas-receberam-senhas-numeradas-de-1-ate-100/',
    143: 'em-uma-seletiva-para-a-final-dos-100-metros-livres-de-natacao-numa-olimpiada-os-atletas-em-suas-r/',
    144: 'o-esquema-i-mostra-a-configuracao-de-uma-quadra-de-basquete/',
    145: 'o-gerente-de-um-cinema-fornece-anualmente-ingressos-gratuitos-para-escolas/',
    146: 'para-resolver-o-problema-de-abastecimento-de-agua-foi-decidida-numa-reuniao-do-condominio/',
    147: 'numa-cidade-cinco-escolas-de-samba-i-ii-iii-iv-e-v-participaram-do-desfile-de-carnaval/',
    148: 'uma-carga-de-100-conteineres-identicos-ao-modelo-apresentado-na-figura-1/',
    149: 'para-o-modelo-de-um-trofeu-foi-escolhido-um-poliedro-p-obtido-a-partir-de-cortes-nos-vertices/',
    150: 'uma-padaria-vende-em-media-100-paes-especiais-por-dia-e-arrecada-com-essas-venda/',
    151: 'o-hpv-e-uma-doenca-sexualmente-transmissivel-uma-vacina-com-eficacia/',
    152: 'o-acrescimo-de-tecnologias-no-sistema-produtivo-industrial-tem-por-objetivo-reduzir-custos-e-aumenta/',
    153: 'para-uma-alimentacao-saudavel-recomenda-se-ingerir-em-relacao-ao-total-de-calorias-diaria/',
    154: 'um-engenheiro-projetou-um-automovel-cujos-vidros-das-portas-dianteiras/',
    155: 'uma-empresa-de-telefonia-celular-possui-duas-antenas-que-serao-por-uma-nova/',
    156: 'um-casal-realiza-um-financiamento-imobiliario-de-r-180-00000/',
    158: 'a-expressao-formula-de-young-e-utilizada-calcular-a-dose-infantil-de-um-medicamento-dada-a-dose/',
    159: 'segundo-dados-apurados-no-censo-2010-para-uma-populacao-de-1018-milhoes-de-brasileiros/',
    160: 'um-pesquisador-ao-explorar-uma-floresta-fotografou-uma-caneta-de-168-cm-de-comprimento-ao-lado-de/',
    161: 'uma-industria-produz-malhas-de-protecao-solar-para-serem-aplicadas-em-vidros/',
    162: 'um-arquiteto-esta-reformando-uma-casa-de-modo-a-contribuir-com-o-meio-ambiente-decide/',
    163: 'a-insulina-e-utilizada-no-tratamento-de-pacientes-com-diabetes-para-o-controle-glicemico/',
    164: 'uma-familia-composta-por-sete-pessoas-adultas-apos-decidir-o-itinerario-de-sua-viagem/',
    165: 'o-proprietario-de-um-parque-aquatico-deseja-construir-uma-piscina-em-suas-dependencias/',
    166: 'alguns-exames-medicos-requerem-uma-ingestao-de-agua-maior-do-que-a-habitual/',
    167: 'uma-familia-fez-uma-festa-de-aniversario-e-enfeitou-o-local-da-festa-com-bandeirinhas-de-papel/',
    168: 'em-uma-escola-a-probabilidade-de-um-aluno-compreender-e-falar-ingles-e-de-30/',
    169: 'o-polimero-de-pet-politereftalato-de-etileno-e-um-dos-plasticos-mais-reciclados-em-todo-o-mundo/',
    170: 'um-concurso-e-composto-por-cinco-etapas-cada-etapa-vale-100-pontos/',
    171: 'o-indice-pluviometrico-e-utilizado-para-mensurar-a-precipitacao-da-agua-da-chuva/',
    172: 'devido-ao-aumento-do-fluxo-de-passageiros-uma-empresa-de-transporte-coletivo-urbano/',
    173: 'deseja-se-comprar-lentes-para-oculos-as-lentes-devem-ter-espessuras-mais-proximas/',
    174: 'um-estudante-esta-pesquisando-o-desenvolvimento-de-certo-tipo-de-bacteria/',
    175: 'a-figura-representa-a-vista-superior-de-uma-bola-de-futebol-americano/',
    176: 'apos-realizar-uma-pesquisa-de-mercado-uma-operadora-de-telefonia-celular-ofereceu/',
    177: 'alguns-medicamentos-para-felinos-sao-administrados-com-base-na-superficie-corporal-do-animal/',
    178: 'para-economizar-em-suas-contas-mensais-de-agua-uma-familia-de-10-pessoas-deseja-construir/',
    179: 'uma-competicao-esportiva-envolveu-20-equipes-com-10-atletas-cada/',
    180: 'segundo-o-instituto-brasileiro-de-geografia-e-estatistica-ibge-produtos-sazonais-sao-aqueles/',
}

ASSAAD = {
    '91e': 'https://plataformaassaad.com.br/?p=24955',
    '91i': 'https://plataformaassaad.com.br/?p=24965',
    '92e': 'https://plataformaassaad.com.br/?p=24960',
    '92i': 'https://plataformaassaad.com.br/?p=24970',
    '93e': 'https://plataformaassaad.com.br/?p=24959',
    '93i': 'https://plataformaassaad.com.br/?p=24969',
    '94e': 'https://plataformaassaad.com.br/?p=24958',
    '94i': 'https://plataformaassaad.com.br/?p=24968',
    '95i': 'https://plataformaassaad.com.br/?p=24967',
    96: 'https://plataformaassaad.com.br/?p=25045',
    97: 'https://plataformaassaad.com.br/?p=25050',
    98: 'https://plataformaassaad.com.br/?p=25049',
    99: 'https://plataformaassaad.com.br/?p=25048',
    100: 'https://plataformaassaad.com.br/?p=25555',
    101: 'https://plataformaassaad.com.br/?p=25640',
    102: 'https://plataformaassaad.com.br/?p=25642',
    103: 'https://plataformaassaad.com.br/?p=25644',
    104: 'https://plataformaassaad.com.br/?p=25647',
    106: 'https://plataformaassaad.com.br/?p=25651',
    108: 'https://plataformaassaad.com.br/?p=25657',
    113: 'https://plataformaassaad.com.br/?p=25669',
    114: 'https://plataformaassaad.com.br/?p=25667',
    115: 'https://plataformaassaad.com.br/?p=25666',
    116: 'https://plataformaassaad.com.br/?p=25665',
    117: 'https://plataformaassaad.com.br/?p=25664',
    118: 'https://plataformaassaad.com.br/?p=25663',
    119: 'https://plataformaassaad.com.br/?p=25662',
    120: 'https://plataformaassaad.com.br/?p=25661',
    121: 'https://plataformaassaad.com.br/?p=25850',
    122: 'https://plataformaassaad.com.br/?p=25860',
    123: 'https://plataformaassaad.com.br/?p=25859',
    124: 'https://plataformaassaad.com.br/?p=25858',
    125: 'https://plataformaassaad.com.br/?p=25857',
    127: 'https://plataformaassaad.com.br/?p=25855',
    128: 'https://plataformaassaad.com.br/?p=25854',
    130: 'https://plataformaassaad.com.br/?p=25852',
    132: 'https://plataformaassaad.com.br/?p=25898',
    133: 'https://plataformaassaad.com.br/?p=25899',
    134: 'https://plataformaassaad.com.br/?p=25905',
    135: 'https://plataformaassaad.com.br/?p=25904',
    136: 'https://plataformaassaad.com.br/?p=25903',
    137: 'https://plataformaassaad.com.br/?p=25902',
    138: 'https://plataformaassaad.com.br/?p=25901',
    140: 'https://plataformaassaad.com.br/?p=25897',
    141: 'https://plataformaassaad.com.br/?p=26131',
    143: 'https://plataformaassaad.com.br/?p=26141',
    144: 'https://plataformaassaad.com.br/?p=26140',
    145: 'https://plataformaassaad.com.br/?p=26139',
    146: 'https://plataformaassaad.com.br/?p=26138',
    147: 'https://plataformaassaad.com.br/?p=26137',
    148: 'https://plataformaassaad.com.br/?p=26136',
    149: 'https://plataformaassaad.com.br/?p=26135',
    150: 'https://plataformaassaad.com.br/?p=26134',
    151: 'https://plataformaassaad.com.br/?p=26177',
    152: 'https://plataformaassaad.com.br/?p=26179',
    153: 'https://plataformaassaad.com.br/?p=26186',
    155: 'https://plataformaassaad.com.br/?p=26185',
    156: 'https://plataformaassaad.com.br/?p=26184',
    157: 'https://plataformaassaad.com.br/?p=26183',
    158: 'https://plataformaassaad.com.br/?p=26182',
    159: 'https://plataformaassaad.com.br/?p=26181',
    160: 'https://plataformaassaad.com.br/?p=26180',
    162: 'https://plataformaassaad.com.br/?p=26750',
    163: 'https://plataformaassaad.com.br/?p=26753',
    164: 'https://plataformaassaad.com.br/?p=26752',
    165: 'https://plataformaassaad.com.br/?p=26751',
    166: 'https://plataformaassaad.com.br/?p=26749',
    167: 'https://plataformaassaad.com.br/?p=26748',
    171: 'https://plataformaassaad.com.br/?p=26776',
    172: 'https://plataformaassaad.com.br/?p=26787',
    173: 'https://plataformaassaad.com.br/?p=26786',
    174: 'https://plataformaassaad.com.br/?p=26785',
    175: 'https://plataformaassaad.com.br/questao-175-caderno-azul-do-enem-2015/',
    179: 'https://plataformaassaad.com.br/questao-179-caderno-azul-do-enem-2015/',
}

AGATHA = {
    '91e': 'https://projetoagathaedu.com.br/questoes-enem/espanhol/lingua-espanhola-2015.php',
    '91i': 'https://projetoagathaedu.com.br/questoes-enem/ingles/lingua-inglesa-2015.php',
    '92e': 'https://projetoagathaedu.com.br/questoes-enem/espanhol/lingua-espanhola-2015.php',
    '92i': 'https://projetoagathaedu.com.br/questoes-enem/ingles/lingua-inglesa-2015.php',
    '93e': 'https://projetoagathaedu.com.br/questoes-enem/espanhol/lingua-espanhola-2015.php',
    '94e': 'https://projetoagathaedu.com.br/questoes-enem/espanhol/lingua-espanhola-2015.php',
    97: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/musica/22-enem-2015-o-rap-palavra-formada-pelas-iniciais-de-rhythm-and-poetry-ritmo-e-poesia-junto-com-as.php',
    98: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/contemporanea/08-enem-2015-primeiro-surgiu-o-homem-nu-de-cabeca-baixa-deus-veio-num-raio-entao-apareceram-os-bichos-que.php',
    99: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/modernismo/18-enem-2015-a-poesia-de-cecilia-meireles-revela-concepcoes-sobre-o-homem-em-seu-aspecto-existencial-em.php',
    101: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/elementos-textuais/15-enem-2015-o-trecho-da-cancao-de-toquinho-e-vinicius-de-moraes-apresenta-marcas-do-genero-textual-carta.php',
    102: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/funcoes-da-linguagem/07-enem-2015-jogue-esses-produtos-no-lixo-comum-alguns-deles-como-oleo-de-cozinha-medicamento-e-tinta-podem-ser.php',
    103: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/elementos-textuais/13-enem-2015-embalagens-usadas-e-residuos-devem-ser-descartados-adequadamente.php',
    108: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/dadaismo-surrealismo-e-o-futurismo/06-enem-2015-um-traco-do-surrealismo-presente-nessa-pintura-e-o-a.php',
    118: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/linguagem-nao-verbal/08-enem-2015-nas-pecas-publicitarias-varios-recursos-verbais-e-nao-verbais-sao-usados-com-o-objetivo-de.php',
    119: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/contemporanea/07-enem-2015-a-reflexao-acerca-do-fazer-poetico-e-um-dos-mais-marcantes-atributos-da-producao-literaria.php',
    125: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/elementos-textuais/14-enem-2015-o-texto-integra-um-guia-de-modelos-e-tecnicas-de-elaboracao-de-textos-e-cumpre-a-funcao-social-de.php',
    128: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/elementos-textuais/16-enem-2015-joao-antonio-de-barros-jota-barros-nasceu-aos-24-de-junho-de-1935-em-gloria-de-goita-pe-marceneiro.php',
    130: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/contemporanea/06-enem-2015-tudo-era-harmonioso-solido-verdadeiro-no-principio-as-mulheres-principalmente-as-mortas-do.php',
    134: 'https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/narracao-e-descricao/08-enem-2015-em-junho-de-1913-embarquei-para-a-europa-a-fim-de-me-tratar-num-sanatorio-suico-escolhi-o-de-clavadel.php',
    144: 'https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/plana/trapezios.php',
    149: 'https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/geometria-espacial-2.php',
    174: 'https://projetoagathaedu.com.br/questoes-enem/matematica-3/funcao-quadratica/maximos-e-minimos.php',
}

OUTRAS = {
    126: 'https://www.estrategiaconcursos.com.br/blog/casa-dos-contos-questao-enem-2015/',
}

# Questões cuja página de resolução apareceu na busca com a letra visível e igual ao gabarito oficial.
# Nas demais (fora deste conjunto) só o endereço apareceu; a resposta foi refeita aqui sem apoio da letra publicada.
SEM_LETRA = {105, 107, 109, 110, 111, 112, 126, 129, 131, 154, 161, 169, 176, 177, 178, 180, "95e"}

ING, ESP, POR = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa"
ART, EDF, MAT = "Artes", "Educação Física", "Matemática"


def _rotulo(k):
    if isinstance(k, str):
        return f"questão {k[:-1]} de {'inglês' if k.endswith('i') else 'espanhol'}"
    return f"questão {k}"


for _k, _s in SLUG.items():
    novo(f"d15_{_k}", f"Resolução da {_rotulo(_k)} da prova azul do 2º dia do ENEM 2015 (Descomplica)", DESC + _s, "comentario")
for _k, _u in ASSAAD.items():
    novo(f"a15_{_k}", f"Resolução comentada da {_rotulo(_k)}, caderno azul do ENEM 2015 (Plataforma Assaad)", _u, "comentario")
for _k, _u in AGATHA.items():
    _t = ("Questões de inglês do ENEM 2015 (Projeto Agatha)" if _k in ("91i", "92i") else
          "Questões de espanhol do ENEM 2015 (Projeto Agatha)" if isinstance(_k, str) else
          f"Resolução da {_rotulo(_k)} do ENEM 2015 (Projeto Agatha)")
    novo(f"g15_{_k}", _t, _u, "comentario")
novo("estr15_126", "Casa dos Contos: questão do ENEM 2015 comentada (Estratégia)", OUTRAS[126], "artigo")


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in SLUG:
        r.append(rec(f"d15_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a15_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g15_{k}", "analise" if isinstance(k, str) else "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}15_{k}" for p, d in (("d", SLUG), ("a", ASSAAD), ("g", AGATHA)) if k in d]
    if k == 126:
        ch.append("estr15_126")
    return recp(*(ch + list(extras) or ["desc15"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = ([DESC + SLUG[k]] if k in SLUG else []) + [d[k] for d in (ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2015-regular-D2-CD7-Q")}
del _s, _i


def _qid(k):
    if isinstance(k, str):
        return f"2015-regular-D2-CD7-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    return f"2015-regular-D2-CD7-Q{k:03d}"


def inep(k):
    """Parágrafo '**Dados do INEP:**' só com a habilidade (decisão da dona: nível de dificuldade fica para outra etapa)."""
    h = _B[_qid(k)].get("habilidade") or {}
    if not h.get("chave"):
        return ""
    area, cod = h["chave"].split()
    nome = "Matemática" if area == "MT" else "Linguagens"
    txt = (h.get("texto") or "").rstrip(".")
    return f"\n\n**Dados do INEP:** habilidade {cod} de {nome}" + (f" ({txt[0].lower() + txt[1:]})" if txt else "") + "."


def hab(k, texto):
    """Parágrafo '**Habilidade na questão:**' (regra 10); confere que o texto cita o código certo do banco."""
    cod = _B[_qid(k)]["habilidade"]["codigo"]
    assert re.search(rf"\b{cod}\b", texto), f"{k}: o argumento precisa citar {cod}"
    return f"\n\n**Habilidade na questão:** {texto}"


def nota(k):
    """Frase de fonte: resolução publicada concorda com o gabarito (letra vista) ou só o endereço foi visto."""
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, argumento):
    """Monta a análise do professor no formato de 2016 (sem nível de dificuldade)."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k) + inep(k) + hab(k, argumento))
