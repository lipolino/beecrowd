"""
Você deve fazer um programa que apresente a sequencia conforme o exemplo abaixo.
	
I=0 J=1
I=0 J=2
I=0 J=3
I=0.2 J=1.2
I=0.2 J=2.2
I=0.2 J=3.2
.....
I=2 J=?
I=2 J=?
I=2 J=?

Entrada
Não há nenhuma entrada neste problema.

Saída
Imprima a sequencia conforme exemplo abaixo.
"""

i = 0

while i <= 2:
    j = 1
    while j <= 3:
        print(f"I={i:g} J={i+j:g}") #:g Mostra o decimal só quando precisa
        j = j + 1     
    i = i + 0.2
