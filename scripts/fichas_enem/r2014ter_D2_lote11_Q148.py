#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia: ficha da Q148 (estava pendente por causa do gabarito).
O gabarito impresso é A, mas os dados levam à E; o banco passou a E (edicoes.json, decisão da Roberta, 22/12).
Link da Plataforma Assaad visto em busca (01/01/2027), sem a letra visível. Contas em r2020dig_D2_contas.py."""
from base import cl, mc, salvar
from r2014ter_D2_comum import MAT, PROVA, fontes, recs, recsp, registrar

registrar("148", "https://plataformaassaad.com.br/?p=41831", sem_letra=True)
SEM = " Não identificamos a conta que leva a essa malha com os dados do enunciado."
F = {"148": mc(
    "Pede-se a malha que mostra o ponto de **partida A** e o de **chegada B** de um trajeto em quatro trechos. Junte os trechos Norte com Sul e Leste com Oeste, e lembre que cada quadradinho mede **500 m**.",
    "Norte e Sul: 3 km − 0,5 km = 2,5 km para o **Norte** (5 quadradinhos).\n\nLeste e Oeste: 2,5 km − 2 km = 0,5 km para o **Oeste** (1 quadradinho).\n\nB fica 5 quadradinhos acima e 1 à esquerda de A: é a malha da alternativa **E**.",
    {"A": "Mostra B 5 quadradinhos a oeste e 2 ao sul de A; pela conta, B fica 1 a oeste e 5 ao norte." + SEM,
     "B": "Mostra B 5 quadradinhos a leste e 2 ao sul de A; pela conta, o saldo é para oeste e para o norte." + SEM,
     "C": "Mostra B 5 quadradinhos a oeste e 2 ao norte de A: os dois sentidos até batem, mas as distâncias não." + SEM,
     "D": "Mostra B 5 quadradinhos a leste e 2 ao norte de A; pela conta, o deslocamento final é para oeste." + SEM},
    "Some os movimentos opostos antes de contar os quadradinhos.",
    recs("148"),
    [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Deslocamentos numa malha em escala")],
    "**Objetivo:** converter frações de quilômetro e representar um deslocamento numa malha.\n\n"
    "**O que facilita:** os trechos seguem só os quatro pontos cardeais.\n\n"
    "**O que dificulta:** juntar sentidos opostos e passar de quilômetros para quadradinhos de 500 m.\n\n"
    "**Atenção ao gabarito:** o gabarito oficial publicado marca A, mas os dados do enunciado levam à E (B 5 "
    "quadradinhos ao norte e 1 a oeste). Este banco adota E. A resposta foi conferida por dois caminhos: a conta dos "
    "saldos e a leitura das cinco malhas.",
    "Peça que desenhem o trajeto trecho a trecho numa folha quadriculada e comparem o ponto final com as alternativas.",
    "Aplicativos de mapa fazem essa mesma composição de deslocamentos.",
    recsp("148"), fontes("148"))}

salvar(PROVA, F)
