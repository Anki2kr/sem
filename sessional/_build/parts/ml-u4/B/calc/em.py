import numpy as np
x = np.array([1,2,3,8,9,10], dtype=float)
sigma = 2.0
mu = np.array([4.0, 6.0])
def e_step(x, mu, s):
    w = np.exp(-(x[:,None]-mu[None,:])**2/(2*s*s))
    return w / w.sum(axis=1, keepdims=True)
for it in range(1, 4):
    E = e_step(x, mu, sigma)
    print(f"iter {it}: mu_in = ({mu[0]:.4f}, {mu[1]:.4f})")
    for xi, row in zip(x, E):
        print(f"  x={xi:g}: E[z1]={row[0]:.4f}  E[z2]={row[1]:.4f}")
    mu = (E * x[:,None]).sum(axis=0) / E.sum(axis=0)
    print(f"  sum E1={E[:,0].sum():.4f} sum E2={E[:,1].sum():.4f}")
    print(f"  -> mu1 = {mu[0]:.4f}, mu2 = {mu[1]:.4f}")
