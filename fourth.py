import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the data
df = pd.read_csv("diode_synthetic.csv")

# Plot conductance for each ideality factor
for n, group in df.groupby("n"):

    Vd = group["V_D (V)"].values
    Id = group["I_D (A)"].values

    # Calculate gd = dID/dVD
    gd = np.gradient(Id, Vd)

    plt.semilogy(
        Vd,
        gd,
        label=f"$n = {n}$"
    )

plt.xlabel("$V_D$ (V)")
plt.ylabel("$g_d$ (S)")
plt.title("Small-Signal Diode Conductance")

plt.legend()
plt.grid(True, which="both")
plt.tight_layout()

plt.show()