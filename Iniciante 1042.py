"""
Leia 3 valores inteiros e ordene-os em ordem crescente.
No final, mostre os valores em ordem crescente, uma linha em branco e em seguida, os valores na sequência como foram lidos.

Entrada
A entrada contem três números inteiros.

Saída
Imprima a saída conforme foi especificado.
"""

A, B, C = map(int, input().split())

numeros = [A, B, C]
numerosSequencia = [A, B, C]
numeros.sort()

for numero in numeros:
    print(numero)
print("")
for numeroSequencia in numerosSequencia:
    print(numeroSequencia)
