"""
Faça um programa que leia 6 valores.
Estes valores serão somente negativos ou positivos (desconsidere os valores nulos).
A seguir, mostre a quantidade de valores positivos digitados.

Entrada
Seis valores, negativos e/ou positivos.

Saída
Imprima uma mensagem dizendo quantos valores positivos foram lidos.
"""

A = float(input())
B = float(input())
C = float(input())
D = float(input())
E = float(input())
F = float(input())

contador = 0

lista1 = [A, B, C, D, E, F]

for lista in lista1:
    if lista > 0:
        contador = contador + 1
    
print(contador, "valores positivos")
