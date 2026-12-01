import random
def aco_sac_a_dos(V, p, C, m=None, alpha=1.0, beta=2.0, rho=0.1, Q=1.0, n_iter=100):
    n = len(V)
    m = m or n
    eta = [V[j] / p[j] for j in range(n)]
    tau = [[1.0] * n for _ in range(n)]
    somme_v = sum(V)
    meilleur_x, meilleur_z = None, -1

    for _ in range(n_iter):
        solutions = []
        for _k in range(m):
            depart = random.choice([j for j in range(n) if p[j] <= C])
            x = [0] * n
            x[depart] = 1
            poids, i, chemin = p[depart], depart, [depart]
            while True:
                cand = [j for j in range(n) if x[j] == 0 and poids + p[j] <= C]
                if not cand:
                    break
                w = [(tau[i][j] ** alpha) * (eta[j] ** beta) for j in cand]
                j = random.choices(cand, weights=w)[0]
                x[j] = 1
                poids += p[j]
                chemin.append(j)
                i = j
            z = sum(V[j] * x[j] for j in range(n))
            solutions.append((chemin, z))
            if z > meilleur_z:
                meilleur_x, meilleur_z = x[:], z
        for a in range(n):
            for b in range(n):
                tau[a][b] *= (1 - rho)
        for chemin, z in solutions:
            for a, b in zip(chemin, chemin[1:]):
                tau[a][b] += Q * z / somme_v
    return meilleur_x, meilleur_z

print(aco_sac_a_dos([10, 7, 4, 9], [5, 4, 3, 6], 10))   # attendu : ([1, 1, 0, 0], 17)
