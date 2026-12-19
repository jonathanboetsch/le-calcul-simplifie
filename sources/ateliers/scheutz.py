# Machine Scheutz : deux demi-courses
# valeurs de la figure 67
u, d1, d2, d3, d4 = 4, 7, 6, 3, 2
for tour in range(5):
    # aller : differences impaires
    d1, d3 = d1 + d2, d3 + d4
    # retour : u et differences paires
    u, d2 = u + d1, d2 + d3
    print(u, d1, d2, d3, d4)
