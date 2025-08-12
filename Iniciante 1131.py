"""
A Federação Gaúcha de Futebol contratou você para escrever um programa para fazer uma estatística do resultado de vários GRENAIS.
Escreva um programa para ler o número de gols marcados pelo Inter e pelo Grêmio em um GRENAL. Logo após escrever a mensagem "Novo grenal (1-sim 2-nao)" e solicitar uma resposta.
Se a resposta for 1, o algoritmo deve ser executado novamente solicitando o número de gols marcados pelos times em uma nova partida, caso contrário deve ser encerrado imprimindo:

- Quantos GRENAIS fizeram parte da estatística.
- O número de vitórias do Inter.
- O número de vitórias do Grêmio.
- O número de Empates.
- Uma mensagem indicando qual o time que venceu o maior número de GRENAIS (ou "Nao houve vencedor", caso termine empatado).

Entrada
O arquivo de entrada contém 2 valores inteiros, correspondentes aos gols marcados pelo Inter e pelo Grêmio respectivamente.
Em seguida háverá um inteiro (1 ou 2), correspondente à repetição do programa.

Saída
Após cada leitura dos gols, deve ser impressa a mensagem "Novo grenal (1-sim 2-nao)".
Quando o algoritmo for encerrado devem ser mostradas as estatísticas conforme a descrição apresentada acima.
Obs: a palavra "Gremio" deve ser impressa sem acento, conforme o exemplo abaixo.
"""

contadorGrenal = 0
contadorInter = 0
contadorGremio = 0
contadorEmpate = 0

while True:
    inter, gremio = map(int, input().split())
    contadorGrenal = contadorGrenal + 1

    if inter > gremio:
        contadorInter = contadorInter + 1
    elif gremio > inter:
        contadorGremio = contadorGremio + 1
    elif gremio == inter:
        contadorEmpate = contadorEmpate + 1
        
    novoGrenal = int(input("Novo grenal (1-sim 2-nao)\n"))

    while novoGrenal != 1 and novoGrenal != 2:
        novoGrenal = int(input("Novo grenal (1-sim 2-nao)\n"))

    if novoGrenal == 1:
        continue
    elif novoGrenal == 2:
        print(f"""{contadorGrenal} grenais
Inter:{contadorInter}
Gremio:{contadorGremio}
Empates:{contadorEmpate}""")
        if contadorInter > contadorGremio:
            print("Inter venceu mais")
        elif contadorGremio > contadorInter:
            print("Gremio venceu mais")
        else:
            print("Nao houve vencedor")
    break
