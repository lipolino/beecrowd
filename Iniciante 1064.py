"""Leia 6 valores. Em seguida, mostre quantos destes valores digitados foram positivos.
Na próxima linha, deve-se mostrar a média de todos os valores positivos digitados, com um dígito após o ponto decimal.

Entrada
A entrada contém 6 números que podem ser valores inteiros ou de ponto flutuante. Pelo menos um destes números será positivo.

Saída
O primeiro valor de saída é a quantidade de valores positivos. A próxima linha deve mostrar a média dos valores positivos digitados.
"""

A = float(input())
B = float(input())
C = float(input())
D = float(input())
E = float(input())
F = float(input())

lista1 = [A, B, C, D, E, F]
soma = 0

contador = 0

for lista in lista1:
    if lista > 0:
        contador = contador + 1
        soma = soma + lista

soma = soma / contador

print(f"{contador} valores positivos")
print(f"{soma:.1f}")

        


