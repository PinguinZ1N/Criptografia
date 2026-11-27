#se é pra cifrar ou decifrar
import decifrar
import cifrar


escolha = input("Deseja mandar mensagem ou decifra-la? (C ou D)")
lista = "" 
frase = []

if escolha == 'C':
    mensagem = input("[MENSAGEM AQ]")

elif escolha == 'D':
    cifra = input("[CIFRA AQ]")
    blocos = cifra.split("-")
    Dec = input("Chave D: ")
    n = input("Chave n: ")
    for bloco in blocos:
        numero = str(decifrar.decifra(bloco, Dec, n))
        lista += numero

else:
    print("ERROR")

for i in range(0, len(lista), 2):
    dupla = int(lista[i:i+2])
    frase.append(decifrar.Converter(dupla))
print("".join(frase))