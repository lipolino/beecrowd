"""
Você deve fazer um programa que apresente a sequencia conforme o exemplo abaixo.
	
I=1 J=7
I=1 J=6
I=1 J=5
I=3 J=7
I=3 J=6
I=3 J=5
...
I=9 J=7
I=9 J=6
I=9 J=5

Entrada
Não há nenhuma entrada neste problema.

Saída
Imprima a sequencia conforme exemplo abaixo
"""

i1 = 1
i2 = 3
i3 = 5
i4 = 7
i5 = 9

numeros = [7, 6, 5]

for num in numeros:
    print(f"I={i1} J={num}")
for num in numeros:
    print(f"I={i2} J={num}")
for num in numeros:
    print(f"I={i3} J={num}")
for num in numeros:
    print(f"I={i4} J={num}")
for num in numeros:
    print(f"I={i5} J={num}")
    
