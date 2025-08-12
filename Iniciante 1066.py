"""
Leia 5 valores Inteiros.
A seguir mostre quantos valores digitados foram pares, quantos valores digitados foram ímpares, quantos valores digitados foram positivos e quantos valores digitados foram negativos.

Entrada
O arquivo de entrada contém 5 valores inteiros quaisquer.

Saída
Imprima a mensagem conforme o exemplo fornecido, uma mensagem por linha, não esquecendo o final de linha após cada uma.
"""

A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

contadorPar = 0
contadorImpar = 0
contadorPositivo = 0
contadorNegativo = 0

lista1 = [A, B, C, D, E]

for lista in lista1:
    if lista % 2 == 0:
        contadorPar = contadorPar + 1
    if lista % 2 ==1:
        contadorImpar = contadorImpar + 1
    if lista > 0:
        contadorPositivo = contadorPositivo + 1
    if lista < 0:
        contadorNegativo = contadorNegativo + 1

print(f"""{contadorPar} valor(es) par(es)
{contadorImpar} valor(es) impar(es)
{contadorPositivo} valor(es) positivo(s)
{contadorNegativo} valor(es) negativo(s)""")
