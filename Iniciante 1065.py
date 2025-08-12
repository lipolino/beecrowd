"""
Faça um programa que leia 5 valores inteiros.
Conte quantos destes valores digitados são pares e mostre esta informação.

Entrada
O arquivo de entrada contém 5 valores inteiros quaisquer.

Saída
Imprima a mensagem conforme o exemplo fornecido, indicando a quantidade de valores pares lidos.
"""

A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

lista1 = [A, B, C, D, E]
contador = 0

for lista in lista1:
    if lista % 2 == 0:
        contador = contador + 1

print(f"{contador} valores pares")


