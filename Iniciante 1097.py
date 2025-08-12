"""
Você deve fazer um programa que apresente a sequencia conforme o exemplo abaixo.

I=1 J=7
I=1 J=6
I=1 J=5
I=3 J=9
I=3 J=8
I=3 J=7

...
I=9 J=15
I=9 J=14
I=9 J=13

Entrada
Não há nenhuma entrada neste problema.

Saída
Imprima a sequencia conforme exemplo abaixo.
"""

numeros = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5]

for i in range(1, 10, 2):
    for num in numeros:
        if num <= 7:
            print(f"I={i} J={num}")
    for num in numeros:
        if num >= 7 and num <= 9:
            print(f"I={i+2} J={num}")
    for num in numeros:
        if num >= 9 and num <= 11:
            print(f"I={i+4} J={num}")
    for num in numeros:
        if num >= 11 and num <= 13:
            print(f"I={i+6} J={num}")
    for num in numeros:
        if num >= 13 and num <= 15:
            print(f"I={i+8} J={num}")
    break

        
    
