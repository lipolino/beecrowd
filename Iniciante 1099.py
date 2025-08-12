"""
Leia um valor inteiro N que é a quantidade de casos de teste que vem a seguir.
Cada caso de teste consiste de dois inteiros X e Y. Você deve apresentar a soma de todos os ímpares existentes "entre" X e Y.

Entrada
A primeira linha de entrada é um inteiro N que é a quantidade de casos de teste que vem a seguir. Cada caso de teste consiste em uma linha contendo dois inteiros X e Y.

Saída
Imprima a soma de todos valores ímpares entre X e Y.
"""

numTeste = int(input())

soma = 0

for teste in range(numTeste):
    x, y = map(int, input().split())

    menor = min(x, y)
    maior = max(x, y)

    for i in range(menor + 1, maior):
        if i % 2 != 0:
            soma = soma + i

    print(soma)
    soma = 0
    
    
    
