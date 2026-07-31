import numpy as np
import matplotlib.pyplot as plt

Npart_fixed = 30
delta = 0
N_coll_max = 20
b_max_global = 10
area_max = np.pi * (b_max_global / 2)**2
mu = 7.5
sigma = 1.0
Nmin = 120
Nmax = 121

def cumulants(data):

    mean = np.mean(data)

    dN = data - mean

    C1 = mean
    C2 = np.mean(dN**2)
    C3 = np.mean(dN**3)
    C4 = np.mean(dN**4) - 3 * C2**2

    return C1, C2, C3, C4

def overlap_area(b):

    if b >= b_max_global:
        return 0.0

    R = b_max_global / 2

    return (
        2 * R**2 * np.arccos(b / b_max_global)
        - 0.5 * b * np.sqrt(b_max_global**2 - b**2)
    )


def sample_b(b_min, b_max):
    r = np.random.uniform(0, 1)
    return np.sqrt((b_max**2 - b_min**2) * r + b_min**2)

def Ncoll_from_b(b):
    x = overlap_area(b) / area_max
    return N_coll_max * x   

def Npart_from_b(b):
    x = overlap_area(b) / area_max
    return int(round(2 * N_coll_max * x ))


def event(N):

    if N <= 0:
        return 0.0

    mean = mu * N
    width = sigma * np.sqrt(N)
    return np.random.normal(mean, width)


def generate_events(Nevents, b_min, b_max):

    N_mult_list = []
    N_part_list = []

    for _ in range(Nevents):

        b = sample_b(b_min, b_max)

        N_part = Npart_from_b(b)
        N_mult = event(Npart_from_b(b)/2)
        N_mult_list.append(N_mult)
        N_part_list.append(N_part)

    return np.array(N_mult_list), np.array(N_part_list)


if __name__ == "__main__":

    Nevents = 200000

    N_mult, N_part = generate_events(Nevents, 0, 3)


    mask = (N_mult >= Nmin) & (N_mult <= Nmax)

    N_part_selected = N_part[mask]


    mask_part = (N_part == Npart_fixed)

    N_mult_fixed_part = N_mult[mask_part]


    C1_mult, C2_mult, C3_mult, C4_mult = cumulants(N_mult)

    C1_part, C2_part, C3_part, C4_part = cumulants(N_part_selected)

    C1_fix, C2_fix, C3_fix, C4_fix = cumulants(N_mult_fixed_part)

    unique_parts = np.unique(N_part_selected)

    C3_sum = 0.0
    C4_sum = 0.0

    weight_sum = 0.0

    for part in unique_parts:


        mask_tmp = (
            (N_part == part) &
            (N_mult >= Nmin) &
            (N_mult <= Nmax)
        )

        mult_tmp = N_mult[mask_tmp]


        if len(mult_tmp) < 20:
            continue


        _, _, C3_tmp, C4_tmp = cumulants(mult_tmp)


        weight = len(mult_tmp)

        C3_sum += C3_tmp * weight
        C4_sum += C4_tmp * weight

        weight_sum += weight


    C3_corr = C3_sum / weight_sum
    C4_corr = C4_sum / weight_sum


    plt.figure(figsize=(16,5))

    plt.subplot(1,3,1)

    plt.hist(
        N_mult,
        bins=80,
        alpha=0.7
    )

    plt.axvline(Nmin, color='red', linestyle='--')
    plt.axvline(Nmax, color='red', linestyle='--')

    plt.title("N_events(N_mult)")
    plt.xlabel("N_mult")
    plt.ylabel("N_events")

    text_left = (
        f"C1={C1_mult:.2f}\n"
        f"C2={C2_mult:.2f}\n"
        f"C3={C3_mult:.2f}\n"
        f"C4={C4_mult:.2f}"
    )

    plt.text(
        0.97,
        0.97,
        text_left,
        transform=plt.gca().transAxes,
        ha='right',
        va='top',
        bbox=dict(facecolor='white', alpha=0.8)
    )

    plt.subplot(1,3,2)

    plt.hist(
        N_part_selected,
        bins=30,
        alpha=0.7
    )

    plt.title(f"N_events(N_part)\n{Nmin} < N_mult < {Nmax}")
    plt.xlabel("N_part")
    plt.ylabel("N_events")

    text_center = (
        f"C1={C1_part:.2f}\n"
        f"C2={C2_part:.2f}\n"
        f"C3={C3_part:.2f}\n"
        f"C4={C4_part:.2f}"
    )

    plt.text(
        0.97,
        0.97,
        text_center,
        transform=plt.gca().transAxes,
        ha='right',
        va='top',
        bbox=dict(facecolor='white', alpha=0.8)
    )

    plt.subplot(1,3,3)

    plt.hist(
        N_mult_fixed_part,
        bins=40,
        alpha=0.7
    )

    plt.title(f"N_events(N_mult)\nN_part = {Npart_fixed}")
    plt.xlabel("N_mult")
    plt.ylabel("N_events")

    text_right = (
        f"C1={C1_fix:.2f}\n"
        f"C2={C2_fix:.2f}\n"
        f"C3={C3_fix:.2f}\n"
        f"C4={C4_fix:.2f}"
    )

    plt.text(
        0.97,
        0.97,
        text_right,
        transform=plt.gca().transAxes,
        ha='right',
        va='top',
        bbox=dict(facecolor='white', alpha=0.8)
    )
    plt.tight_layout()
    plt.show()
    print("\n--- Corrected cumulants inside multiplicity class ---")
    print(f"<C3> = {C3_corr:.4f}")
    print(f"<C4> = {C4_corr:.4f}")