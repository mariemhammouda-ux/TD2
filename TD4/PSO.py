import random
def f(x):
    return -x * x + 4 * x
def initialisation(n, a=-5, b=5):
    vmax = b - a
    x = [random.uniform(a, b) for _ in range(n)]
    v = [random.uniform(-vmax, vmax) for _ in range(n)]
    pbest = x[:]
    gbest = max(pbest, key=f)
    return x, v, pbest, gbest

def pso(n=10, t_max=50, c1=0.8, c2=2, c3=2, a=-5, b=5):
    x, v, pbest, gbest = initialisation(n, a, b)
    for _ in range(t_max):
        for i in range(n):
            r1, r2 = random.random(), random.random()
            v[i] = c1 * v[i] + c2 * r1 * (pbest[i] - x[i]) + c3 * r2 * (gbest - x[i])
            x[i] = min(max(x[i] + v[i], a), b)
            if f(x[i]) > f(pbest[i]):
                pbest[i] = x[i]
            if f(x[i]) > f(gbest):
                gbest = x[i]
    return gbest, f(gbest)
print(pso())   # attendu : environ (2.0, 4.0)
