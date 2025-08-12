"""
Leia 2 valores inteiros X e Y. A seguir, calcule e mostre a soma dos números impares entre eles.

Entrada
O arquivo de entrada contém dois valores inteiros.

Saída
O programa deve imprimir um valor inteiro.
Este valor é a soma dos valores ímpares que estão entre os valores fornecidos na entrada que deverá caber em um inteiro.
"""

num1 = int(input())
num2 = int(input())

soma = 0

inicio = min(num1, num2)
fim = max(num1,num2)

for x in range(inicio + 1, fim):
    if x % 2 == 1:
        soma += x

print(soma)
