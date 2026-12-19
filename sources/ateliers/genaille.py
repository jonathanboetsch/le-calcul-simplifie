# Reglettes de Genaille : suivre les triangles
n = 42457
m = 8
ligne = 0
res = ""
ch = [int(c) for c in str(n)]
for c in reversed(ch):
    v = c * m + ligne
    print("reglette", c, "ligne", ligne,
          "->", v % 10)
    res = str(v % 10) + res
    ligne = v // 10
print(n, "x", m, "=", str(ligne) + res)
