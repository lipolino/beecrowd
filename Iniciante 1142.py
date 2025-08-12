"""
Escreva um programa que leia um valor inteiro N.
Este N é a quantidade de linhas de saída que serão apresentadas na execução do programa.

Entrada
O arquivo de entrada contém um número inteiro positivo N.

Saída
Imprima a saída conforme o exemplo fornecido.
"""

num_teste = int(input())

contador = 0

for num in range(num_teste):
    print(contador+1, contador+2, contador+3, 'PUM')
    contador += 4
