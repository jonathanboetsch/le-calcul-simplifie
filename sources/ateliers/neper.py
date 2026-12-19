# Batons de Neper : produit par un chiffre
n = 365
m = 7
ret = 0
res = ""
ch = [int(c) for c in str(n)]
for c in reversed(ch):
    p = c * m
    diz, uni = p // 10, p % 10
    s = uni + ret
    res = str(s % 10) + res
    ret = diz + s // 10
    print(c, "x", m, "=", diz, "/", uni)
print(n, "x", m, "=", str(ret) + res)
