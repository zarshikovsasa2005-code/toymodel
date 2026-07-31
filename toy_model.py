import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde, norm


N_coll_max = 20
b_max = 10

mu = 7.5
sigma = 1.0

def cumulants(data):
    mean = np.mean(data)
    dN = data - mean

    C1 = mean
    C2 = np.mean(dN**2)
    C3 = np.mean(dN**3)
    C4 = np.mean(dN**4) - 3*C2**2

    return C1, C2, C3, C4


def sample_b():
    r = np.random.uniform(0, 1)
    return 3 * np.sqrt(r)

def sample_b_narrow():
    b0 = 2
    width = 0.3
    return np.random.uniform(b0 - width, b0 + width)


def event(N_coll):
    if N_coll <= 0:
        return 0
    n = np.random.normal(loc=mu, scale=sigma, size=N_coll)
    return np.sum(n)


def generate_fixed(Nevents=10000):
    return np.array([event(20) for _ in range(Nevents)])

def generate_narrow_b(Nevents=10000):
    events = []
    for _ in range(Nevents):
        b = sample_b_narrow()
        N_coll = round(N_coll_max * (1 - b / b_max))
        events.append(event(N_coll))
    return np.array(events)

def generate_full_b(Nevents=10000):
    events = []
    for _ in range(Nevents):
        b = sample_b()
        N_coll = round(N_coll_max * (1 - b / b_max))
        events.append(event(N_coll))
    return np.array(events)


def plot_smooth(data, label):
    kde = gaussian_kde(data)
    x = np.linspace(min(data), max(data), 500)
    y = kde(x)
    plt.plot(x, y, label=label)


def plot_gaussian_fit(data, label):
    mu, sigma = norm.fit(data)
    x = np.linspace(min(data), max(data), 500)
    y = norm.pdf(x, mu, sigma)
    plt.plot(x, y, '--', label=f"{label} fit")
    return mu, sigma


if __name__ == "__main__":

    Nevents = 200000

    fixed = generate_fixed(Nevents)
    narrow = generate_narrow_b(Nevents)
    full = generate_full_b(Nevents)


    print("FIXED b:", cumulants(fixed))
    print("NARROW 2 b:", cumulants(narrow))
    print("FULL b:", cumulants(full))

    plt.figure(figsize=(15,4))

    C1_f, C2_f, C3_f, C4_f = cumulants(fixed)
    plt.subplot(1,3,1)
    plt.hist(fixed, bins=60,  alpha=0.3)
    plt.legend()
    plt.xlabel("N_mult")
    plt.ylabel("N_events")
    plt.title(f"Fixed b, C3={C3_f:.2f}, C4={C4_f:.2f}")
    C1_n, C2_n, C3_n, C4_n = cumulants(narrow)
    plt.subplot(1,3,2)
    plt.hist(narrow, bins=80, alpha=0.3)
    plt.legend()
    plt.xlabel("N_mult")
    plt.ylabel("N_events")
    plt.title(f"b = 2 +- 0,3, C3={C3_n:.2f}, C4={C4_n:.2f}")
    C1_b, C2_b, C3_b, C4_b = cumulants(full)
    plt.subplot(1,3,3)
    plt.hist(full, bins=80, alpha=0.3)
    plt.legend()
    plt.xlabel("N_mult")
    plt.ylabel("N_events")
    plt.title(f"from 0 to 3, C3={C3_b:.2f}, C4={C4_b:.2f}")
    plt.tight_layout()
    plt.show()