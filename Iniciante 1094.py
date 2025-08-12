"""
Maria acabou de iniciar seu curso de graduação na faculdade de medicina
e precisa de sua ajuda para organizar os experimentos de um laboratórioo qual ela é responsável.
Ela quer saber no final do ano, quantas cobaias foram utilizadas no laboratório e o percentual de cada tipo de cobaia utilizada.

Este laboratório em especial utiliza três tipos de cobaias: sapos, ratos e coelhos.
Para obter estas informações, ela sabe exatamente o número de experimentos que foram realizados,
o tipo de cobaia utilizada e a quantidade de cobaias utilizadas em cada experimento.

Entrada
A primeira linha de entrada contém um valor inteiro N que indica os vários casos de teste que vem a seguir.
Cada caso de teste contém um inteiro Quantia (1 ≤ Quantia ≤ 15) que representa
a quantidade de cobaias utilizadas e um caractere Tipo ('C', 'R' ou 'S'), indicando o tipo de cobaia (R:Rato S:Sapo C:Coelho).

Saída
Apresente o total de cobaias utilizadas, o total de cada tipo de cobaia utilizada
e o percentual de cada uma em relação ao total de cobaias utilizadas, sendo que o percentual deve ser apresentado com dois dígitos após o ponto.
"""

numTeste = int(input())

contCoelhos = 0
contRatos = 0
contSapos = 0

for teste in range(numTeste):
    qtdCobaia, cobaia = input().split()
    qtdCobaia = int(qtdCobaia)

    if cobaia == "C":
        contCoelhos = contCoelhos + qtdCobaia
    if cobaia == "R":
        contRatos = contRatos + qtdCobaia
    if cobaia == "S":
        contSapos = contSapos + qtdCobaia

    total = contCoelhos + contRatos + contSapos
    percCoelhos = (contCoelhos / total) * 100
    percRatos = (contRatos / total) * 100
    percSapos = (contSapos / total) * 100

print(f"""Total: {total} cobaias
Total de coelhos: {contCoelhos}
Total de ratos: {contRatos}
Total de sapos: {contSapos}
Percentual de coelhos: {percCoelhos:.2f} %
Percentual de ratos: {percRatos:.2f} %
Percentual de sapos: {percSapos:.2f} %""")

    
    
