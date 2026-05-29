import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind, f_oneway

# ===== load XVG =====
rosarin_data = np.loadtxt(
    "rosarin_hbnum2.xvg",
    comments=["@", "#"]
)

rosavin_data = np.loadtxt(
    "rosavin_hbnum2.xvg",
    comments=["@", "#"]
)

# ===== H-bond column =====
rosarin = rosarin_data[:,1]
rosavin = rosavin_data[:,1]

# ===== occupancy =====
rosarin_occ = np.sum(rosarin > 0) / len(rosarin) * 100
rosavin_occ = np.sum(rosavin > 0) / len(rosavin) * 100

# ===== statistics =====
mean_rosarin = np.mean(rosarin)
mean_rosavin = np.mean(rosavin)

sd_rosarin = np.std(rosarin, ddof=1)
sd_rosavin = np.std(rosavin, ddof=1)

sem_rosarin = sd_rosarin / np.sqrt(len(rosarin))
sem_rosavin = sd_rosavin / np.sqrt(len(rosavin))

# ===== statistics test =====
t_stat, p_value = ttest_ind(rosarin, rosavin)

f_value, p_anova = f_oneway(rosarin, rosavin)

# ===== table =====
table = pd.DataFrame({
    "Compound": ["Rosarin", "Rosavin"],
    "Mean_Hbond": [mean_rosarin, mean_rosavin],
    "SD": [sd_rosarin, sd_rosavin],
    "SEM": [sem_rosarin, sem_rosavin],
    "Occupancy_%": [rosarin_occ, rosavin_occ]
})

print(table)

print("\nT-test p-value =", p_value)
print("ANOVA F-value =", f_value)
print("ANOVA p-value =", p_anova)

# ===== graph =====
means = [mean_rosarin, mean_rosavin]
sems = [sem_rosarin, sem_rosavin]

labels = ["Rosarin", "Rosavin"]

plt.bar(labels, means, yerr=sems, capsize=5)

plt.ylabel("Average H-bond Number")
plt.title(f"F={f_value:.2f}, p={p_anova:.4f}")

plt.show()
