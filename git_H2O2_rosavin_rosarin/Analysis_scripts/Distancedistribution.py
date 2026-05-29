import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def load_xvg(filename):
    data = []
    with open(filename) as f:
        for line in f:
            if line.startswith(('@', '#')):
                continue
            parts = line.split()
            data.append([float(x) for x in parts])
    return np.array(data)

# load
rosavin = load_xvg("../rosavin/mindist.xvg")
rosarin = load_xvg("mindist.xvg")

# distance columns
rsv = rosavin[:,1]
rsr = rosarin[:,1]

# ===== statistics =====
mean_rsv = np.mean(rsv)
mean_rsr = np.mean(rsr)

sd_rsv = np.std(rsv, ddof=1)
sd_rsr = np.std(rsr, ddof=1)

sem_rsv = stats.sem(rsv)
sem_rsr = stats.sem(rsr)

# Welch t-test
t_stat, p_value = stats.ttest_ind(rsv, rsr, equal_var=False)

print("===== Statistics =====")
print(f"Rosavin Mean ± SEM : {mean_rsv:.4f} ± {sem_rsv:.4f} nm")
print(f"Rosarin Mean ± SEM : {mean_rsr:.4f} ± {sem_rsr:.4f} nm")

print("\n===== Additional =====")
print(f"Rosavin SD : {sd_rsv:.4f}")
print(f"Rosarin SD : {sd_rsr:.4f}")

print("\n===== Welch t-test =====")
print(f"t-statistic : {t_stat:.4f}")
print(f"p-value     : {p_value:.6e}")

# ===== time series =====
plt.figure()
plt.plot(rosavin[:,0], rsv, label="rosavin")
plt.plot(rosarin[:,0], rsr, label="rosarin")

plt.axhline(0.35, linestyle='--')

plt.xlabel("Time (ps)")
plt.ylabel("Minimum Distance (nm)")
plt.title("H2O2–Ligand Minimum Distance")
plt.legend()

plt.savefig("mindist_time.png", dpi=300)

# ===== histogram =====
plt.figure()
plt.hist(rsv, bins=50, alpha=0.5, label="rosavin")
plt.hist(rsr, bins=50, alpha=0.5, label="rosarin")

plt.axvline(0.35, linestyle='--')

plt.xlabel("Minimum Distance (nm)")
plt.ylabel("Frequency")
plt.title("Distance Distribution")
plt.legend()

plt.savefig("Distancedistribution.png", dpi=300)

plt.show()
