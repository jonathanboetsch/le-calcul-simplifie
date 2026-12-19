# Retenue continue de Tchebichef
def tambours(n, k):
    # position de chaque tambour,
    # en chiffres
    return [n / 10**i % 10
            for i in range(k)]

def lire(pos):
    # on retire l'avance due
    # au tambour de droite
    res, avance = "", 0
    for p in pos:
        c = int(round(p - avance)) % 10
        res = str(c) + res
        avance = (c + avance) / 10
    return res

for n in (8, 9, 10, 99, 100, 365):
    pos = tambours(n, 3)
    print(lire(pos), pos)
