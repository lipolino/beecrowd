"""
Leia os quatro valores correspondentes aos eixos x e y de dois pontos quaisquer no plano, p1(x1,y1) e p2(x2,y2) e calcule a distância entre eles, mostrando 4 casas decimais, segundo a fórmula:

Distancia = raizquadrada((x2 - x1)**2 + (y2 - y1)**2)

Entrada
O arquivo de entrada contém duas linhas de dados. A primeira linha contém dois valores de ponto flutuante: x1 y1 e a segunda linha contém dois valores de ponto flutuante x2 y2.

Saída
Calcule e imprima o valor da distância segundo a fórmula fornecida, considerando 4 casas decimais.
"""

import math

linha1 = input()
valores1 = linha1.split()

x1 = float(valores1[0])
y1 = float(valores1[1])

linha2 = input()
valores2 = linha2.split()

x2 = float(valores2[0])
y2 = float(valores2[1])

distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print(f"{distancia:.4f}")

