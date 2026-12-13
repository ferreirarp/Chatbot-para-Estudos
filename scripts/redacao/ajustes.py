"""Correções conferidas à mão (olhando a imagem da página) sobre o rascunho
automático de extrair.py. Cada entrada diz o que muda em um texto motivador.

Campos usados em AJUSTES[id][numero_do_texto]:
- "texto": lista de parágrafos que substitui o rascunho. Em gráficos e
  infográficos é a transcrição das palavras e números que aparecem na imagem,
  em ordem de leitura (marcada com "transcrito_da_imagem": True).
- "fonte": referência correta (quando o rascunho a misturou com o gráfico).
- "visual": True/False, se o texto é (ou tem) uma imagem que precisa ser vista.
- "descricao": descrição da imagem escrita por nós (não é texto do INEP);
  a página deve mostrá-la como "Descrição da imagem".
- "prefixo": parágrafos que o rascunho perdeu no começo.
Também é possível ajustar campos gerais da proposta com a chave "_proposta".
"""

AJUSTES: dict[str, dict[str, dict]] = {
    "2016_regular": {
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Intolerância Religiosa no Brasil",
                "Fiéis de religiões afro-brasileiras são as principais vítimas de discriminação",
                "Número de denúncias por religião (2011 a 2014*): Afro-brasileira 75; Evangélica 58; Espírita 27; "
                "Católica 22; Ateus 8; Judaica 6; Islâmica 5; Outras 15.",
                "1 denúncia a cada 3 dias. 213 denúncias com religião não informada.",
                "20% dos episódios relatados em 2013 envolveram violência física. "
                "12% dos episódios relatados até jul. 2014 envolveram violência física.",
                "*Até jul. 2014",
            ],
            "fonte": "Fonte: Secretaria de Direitos Humanos da Presidência da República. "
                     "Disponível em: www1.folha.uol.com.br. Acesso em: 31 maio 2016 (adaptado).",
        },
    },
    "2016_reaplicacao": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "O CAMINHO DO DESPERDÍCIO NO BRASIL",
                "10% de todo o desperdício ocorre ainda na colheita; 50% ocorre no manuseio e transporte; "
                "30% ocorre nas centrais de abastecimento (CEASAS); 10% são diluídos entre supermercados e consumidores.",
            ],
        },
    },
    "2017_regular": {
        "I": {"prefixo": ["CAPÍTULO IV"]},
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Matrículas de Surdos na Educação Básica - Educação Especial",
                "Gráfico de linhas, de 2011 a 2016, com o total de matrículas (em milhar) em duas séries: "
                "“classes comuns (alunos incluídos)” e “classes especiais/escolas exclusivas”.",
            ],
            "descricao": "A linha das classes comuns fica sempre acima de 20 mil matrículas (entre cerca de 21 e 27 mil, caindo a partir de 2012); "
                         "a das classes especiais/escolas exclusivas fica abaixo de 10 mil e cai ao longo do período.",
        },
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "SOU SURDO E PÓS-GRADUADO EM MARKETING.",
                "E NA SUA EMPRESA, TEM ESPAÇO PARA MIM?",
                "TRABALHO NÃO TOLERA PRECONCEITO. VALORIZE AS DIFERENÇAS.",
            ],
            "descricao": "Peça de campanha com a foto de um homem de óculos, em close, ao lado das frases.",
            "fonte": "Disponível em: http://servicos.prt4.mpt.mp.br. Acesso em: 3 jun. 2017 (adaptado).",
        },
    },
    "2017_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "NAYANA JÁ OUVIU QUE QUANDO A MULHER É MAIS ALTA DO QUE O HOMEM, O CASAL FICA “FEIO”.",
                "A NAYANA E O BETO TRANSBORDAM FELICIDADE, E NÃO ENTENDEM COMO ALGUÉM PODE ACHAR O AMOR ALGO FEIO.",
            ],
            "descricao": "Ilustração de um casal abraçado e sorridente, em que a mulher é mais alta que o homem.",
            "fonte": "ROSSETTI, C. Disponível em: www.carolrossetti.com.br. Acesso em: 21 jul. 2017.",
        },
    },
    "2018_regular": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Utilização da Internet",
                "64,7% das pessoas de 10 anos ou mais de idade utilizaram a internet (homens: 63,8%; mulheres: 65,5%).",
                "Cerca de 85% dos jovens de 18 a 24 anos de idade e 25% das pessoas de 60 anos ou mais de idade utilizaram a internet.",
                "Finalidade do acesso à Internet (%): 94,2 – enviar ou receber mensagens de texto, voz ou imagens por "
                "aplicativos diferentes de e-mail; 76,4 – assistir a vídeos, inclusive programas, séries e filmes; "
                "73,3 – conversar por chamada de voz ou vídeo; 69,3 – enviar ou receber e-mails (correio eletrônico).",
            ],
        },
    },
    "2018_reaplicacao": {
        "I": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Evolução do mercado de trabalho",
                "Veja o número de pessoas segundo a forma de trabalho (em milhões)",
                "Gráfico de linhas de 2012 a 2017. Valores de 2017: ocupados com carteira de trabalho 33,3; "
                "conta própria (autônomos e informais) 23,2; desocupados 12,3; ocupados sem carteira de trabalho 11,1.",
            ],
            "descricao": "A linha dos ocupados com carteira de trabalho fica perto de 35 milhões até 2014 e cai até 33,3 em 2017; "
                         "a dos desocupados fica abaixo de 10 milhões até 2014 e sobe para 12,3 milhões em 2017, "
                         "passando a linha dos ocupados sem carteira.",
            "fonte": "FONTE: Portal G1 com dados do IBGE. Disponível em: https://g1.globo.com. Acesso em: 7 maio 2018 (adaptado).",
        },
        "III": {"descricao": "Acima do texto, foto de pessoas indígenas coletando sementes em área de mata.",
                "visual": True},
    },
}

# Propostas já comparadas, texto a texto, com a imagem da página.
CONFERIDOS: set[str] = {
    "2016_regular", "2016_reaplicacao", "2017_regular", "2017_reaplicacao",
    "2018_regular", "2018_reaplicacao",
}
