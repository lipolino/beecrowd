"""
Neste problema, você deverá ler 3 palavras que definem o tipo de animal possível segundo o esquema abaixo, da esquerda para a direita.
Em seguida conclua qual dos animais seguintes foi escolhido, através das três palavras fornecidas.

vertebrado - ave - carnivoro = aguia
vertebrado - ave - onivoro = pomba
vertebrado - mamifero - onivoro = homem
vertebrado - mamifero - herbivoro = vaca
invertebrado - inseto - hematofago = pulga
invertebrado - inseto - herbivoro = lagarta
invertebrado - anelideo - hematofago = sanguessuga
invertebradp - anelideo - onivoro = minhoca

Entrada
A entrada contém 3 palavras, uma em cada linha, necessárias para identificar o animal segundo a figura acima, com todas as letras minúsculas.

Saída
Imprima o nome do animal correspondente à entrada fornecida.
"""

colunaVertebral = input()
gruposAnimais = input()
animais = input()

if colunaVertebral == "vertebrado":
    if gruposAnimais == "ave":
        if animais == "carnivoro":
            print("aguia")
        if animais == "onivoro":
            print("pomba")
        
    if gruposAnimais == "mamifero":
        if animais == "onivoro":
            print("homem")
        if animais == "herbivoro":
            print("vaca")

else:
    if gruposAnimais == "inseto":
        if animais == "hematofago":
            print("pulga")
        if animais == "herbivoro":
            print("lagarta")

    if gruposAnimais == "anelideo":
        if animais == "hematofago":
            print("sanguessuga")
        if animais == "onivoro":
            print("minhoca")
    
