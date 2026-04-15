import numpy as np
import matplotlib.pyplot as plt


def get_offset(k, offset):
    dk = k + offset
    if dk < 0:
        dk = N - 1
    elif dk >= N:
        dk = 0
    return dk


def dphi_2(phi, component, x, y):
    kinetic_term = 0
    offsets = [-1, 1]

    for x_offset in offsets:
        dx = get_offset(x, x_offset)
        kinetic_term += (phi[dx][y] - component)**2
    for y_offset in offsets:
        dy = get_offset(y, y_offset)
        kinetic_term += (phi[x][dy] - component)**2
    kinetic_term /= 2

    return kinetic_term


def S(phi, component, x, y, m, lambd):
    sum = 0
    kinetic_term = dphi_2(phi, component, x, y)
    sum += kinetic_term + (m ** 2 / 2) * component**2 + lambd * component**4
    return sum


def measure_phi(phi, power=1):
    return np.mean(phi**power)


def autocorrelation(data, max_lag):
    data = np.array(data)
    mean = np.mean(data)
    var = np.var(data)

    acf = []
    for lag in range(max_lag):
        c = 0
        for t in range(len(data) - lag):
            c += (data[t] - mean) * (data[t + lag] - mean)

        norm_factor = (len(data) - lag)
        if norm_factor > 0:
            c /= (len(data) - lag)
        else:
            c = 0
        acf.append(c / var)

    return np.array(acf)


def random_step(delta):
    return np.random.normal() * delta


def metropolis_iterate(phi, N, n, m, lambd, delta):
    measurements = []
    accepted = 0
    total = 0

    for _ in range(n):
        for x in range(N):
            for y in range(N):
                phi_old = phi[x][y]
                phi_new = phi_old + random_step(delta)

                phi[x][y] = phi_new
                S_new = S(phi, phi_new, x, y, m, lambd)

                phi[x][y] = phi_old
                S_old = S(phi, phi[x][y], x, y, m, lambd)

                dS = S_new - S_old

                if np.random.rand() < np.exp(-dS):
                    phi[x][y] = phi_new
                    accepted += 1
                total += 1
        measurements.append(measure_phi(phi))
    acc_rate = accepted / total
    print("Acceptance rate of metropolis run: ", acc_rate)
    return phi, measurements


# Definition of Parameters
N = 20       # lattice length
d = 2        # dimension
m = 1        # mass
n = 200       # iterations
lambd = 0.5  # lambda
delta = 0.65    # step sizea

# Create initial State
phi = np.random.normal(0, 1, size=(N, N))

# Simulation
phi, measurements = metropolis_iterate(phi, N, n, m, lambd, delta)

# Autocorrelation
acf = autocorrelation(measurements, max_lag=50)

print("⟨phi⟩ =", measurements[-1])
print("Autokorrelation:", acf)


plt.figure()
plt.plot(measurements)
plt.xlabel("Sweep")
plt.ylabel("⟨φ⟩")
plt.title("Zeitreihe von ⟨φ⟩")
plt.grid()
plt.show()
