import numpy as np
import pandas as pd

Is = 1e-12
Vt = 0.02585

Vd = np.arange(0, 0.81, 0.01)

data = []

for n in [1.0, 1.5, 2.0]:

    Id = Is * (np.exp(Vd / (n * Vt)) - 1)

    for voltage, current in zip(Vd, Id):
        data.append([voltage, n, current])

df = pd.DataFrame(data, columns=["V_D (V)", "n", "I_D (A)"])

df.to_csv("diode_synthetic.csv", index=False)

print("Data saved successfully!")
print(df.head())