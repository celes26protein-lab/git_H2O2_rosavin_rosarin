import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def read_xvg(filename):
    x = []
    y = []

    with open(filename) as f:
        for line in f:
            if line.startswith(("@", "#")):
                continue

            cols = line.split()

            x.append(float(cols[0]))
            y.append(float(cols[1]))

    return np.array(x), np.array(y)

# Load
time1, rosavin = read_xvg("rosavin_h2o2_mindist.xvg")
time2, rosarin = read_xvg("rosarin_h2o2_mindist.xvg")

# Means
mean_rosavin = np.mean(rosavin)
mean_rosarin = np.mean(rosarin)

# Welch t-test
t_stat, p_value = stats.ttest_ind(
    rosavin,
    rosarin,
    equal_var=False
)

# F-value (variance ratio)
var1 = np.var(rosavin, ddof=1)
var2 = np.var(rosarin, ddof=1)

f_value = var1 / var2

# Plot
plt.figure(figsize=(10,5))

plt.plot(time1, rosavin,
         label=f"Rosavin (mean={mean_rosavin:.3f} nm)",
         alpha=0.8)

plt.plot(time2, rosarin,
         label=f"Rosarin (mean={mean_rosarin:.3f} nm)",
         alpha=0.8)

# Mean lines
plt.axhline(mean_rosavin,
            linestyle="--")

plt.axhline(mean_rosarin,
            linestyle="--")

# Text box
textstr = (
    f"Welch t-test p = {p_value:.3e}\n"
    f"F-value = {f_value:.3f}"
)

plt.text(
    0.79,
    1,
    textstr,
    transform=plt.gca().transAxes,
    verticalalignment='top',
    bbox=dict(boxstyle='round',
              facecolor='white',
              alpha=0.8)
)

plt.xlabel("Time (ps)")
plt.ylabel("Minimum distance (nm)")
plt.title("Rosavin vs Rosarin H2O2 mindist")

plt.legend()

plt.tight_layout()
plt.show()
