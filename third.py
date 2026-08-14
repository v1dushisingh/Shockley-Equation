import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("diode_synthetic.csv")

for n, group in df.groupby("n"):

    plt.semilogy(
        group["V_D (V)"],
        group["I_D (A)"],
        label=f"$n = {n}$"
    )

plt.xlabel("$V_D$ (V)")
plt.ylabel("$I_D$ (A)")
plt.title("Shockley Diode Characteristics - Log Scale")

plt.legend()
plt.grid(True, which="both")
plt.tight_layout()

plt.show()