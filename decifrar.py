#decifrar
def MultiplicarRestos(binario: list[int], congruente: list[int], n: int):
    total = 1
    for i in range(len(binario)):
        if binario[i] == 1:
            total = total * congruente[i]
    return int(total) % int(n) 

def Potencia(contador: int, tamanho: int, bloco: int, n: int) -> list[int]:
    bloco = int(bloco)
    if tamanho == contador:
        return []
    valor = int(bloco ** (2**contador)) % int(n)
    return Potencia(contador+1, tamanho, bloco , n) + [valor]

def BaseDois(D: int):
    if D == 0:
        return []
    return BaseDois(int(D) // 2) + [int(D) % 2]

def CalcularResto(bloco: int, D: int, n: int):
    binario = BaseDois(D)
    congruente = Potencia(0 ,len(binario), bloco, n)
    return MultiplicarRestos(binario, congruente, n)
    

def decifra(bloco, Dec, n):
    return CalcularResto(bloco, Dec, n)

def Converter(dupla):
    match dupla:
        case 11: return "A"
        case 12: return "B"
        case 13: return "C"
        case 14: return "D"
        case 15: return "E"
        case 16: return "F"
        case 17: return "G"
        case 18: return "H"
        case 19: return "I"
        case 21: return "J"
        case 22: return "K"
        case 23: return "L"
        case 24: return "M"
        case 25: return "N"
        case 26: return "O"
        case 27: return "P"
        case 28: return "Q"
        case 29: return "R"
        case 31: return "S"
        case 32: return "T"
        case 33: return "U"
        case 34: return "V"
        case 35: return "W"
        case 36: return "X"
        case 37: return "Y"
        case 38: return "Z"
        case 39: return " "
        case 41: return "."
        case 42: return ","
        case 43: return "!"
        case 44: return "?"