import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("diode_synthetic.csv")

# Plot one curve for each ideality factor
for n, group in df.groupby("n"):

    plt.plot(
        group["V_D (V)"],
        group["I_D (A)"],
        label=f"$n = {n}$"
    )

# Labels
plt.xlabel("$V_D$ (V)")
plt.ylabel("$I_D$ (A)")

# Title
plt.title("Shockley Diode Characteristics")

# Legend and grid
plt.legend()
plt.grid(True)

# Adjust spacing
plt.tight_layout()

# Show graph
plt.show()