import numpy as np


def SEL(taus, Sun2, rhohat2, Ds):
    mu = 1
    Sun2_norm = np.linalg.norm(Sun2)

    tau1 = taus[0]
    tau3 = taus[1]
    tau = taus[2]

    D0 = Ds[0]
    D21 = Ds[1]
    D22 = Ds[2]
    D23 = Ds[3]

    A1 = tau3 / tau
    B1 = A1 / 6 * (tau ** 2 - tau3 ** 2)
    A3 = -tau1 / tau
    B3 = A3 / 6 * (tau ** 2 - tau1 ** 2)

    A = (A1 * D21 - D22 + A3 * D23) / (-D0)
    B = (B1 * D21 + B3 * D23) / (-D0)

    E = -2 * (np.dot(rhohat2, Sun2))
    F = Sun2_norm ** 2

    a = -(A ** 2 + A * E + F)
    b = - mu * (2 * A * B + B * E)
    c = -mu ** 2 * B ** 2


    root = np.polynomial.polynomial.polyroots([c, 0, 0, b, 0, 0, a, 0, 1])

    root_list = []
    for i in range(len(root)):
        if root[i] > 0:
            if root[i].real:
                root_list.append(float(root[i]))

    rhos_result = []
    for i in range(len(root_list)):
        rhos = A + mu * B / root_list[i]**3
        rhos_result.append(float(rhos))

    return root_list, rhos_result


taus = [-0.15481889055, 0.15481889055, 0.3096377811]
Sun2 = [-0.2398478458274071, 0.9065739917845802, 0.3929623749770952] #from JPL
rhohat2 = [-0.8518563498182248, -0.2484702599212149, 0.4610892421311239] #from observation
Ds = [-0.0010461861084885213, -0.17297581974209159, -0.17201260125558127, -0.16712421570714076] #from rhohat #from observation
root, rhos = SEL(taus, Sun2, rhohat2, Ds)
print(" root: ", root, "\n",
      "rhos: ", rhos, "\n")
