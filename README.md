# Shockley Diode Equation (Bonus Question)

**Name:** Vidushi Singh

**Roll Number:** 25EC01053

Synthetic diode data is generated with numpy from the Shockley equation
I_D = I_S (exp(V_D / (n V_T)) - 1), with I_S = 1e-12 A, V_T = 0.02585 V,
V_D swept from 0 to 0.8 V in steps of 0.01 V, and n = 1.0, 1.5, 2.0.

## How to Run

```
pip install numpy matplotlib
python diode_iv.py
```

The script saves three figures in the repository folder.

## Outputs

| Figure | File | Description |
|--------|------|-------------|
`second.png` | I_D vs V_D for n = 1.0, 1.5, 2.0 (linear scale) |
`third.png` | Same data with log-scale y-axis |
`fourth.png` | Small-signal conductance g_d = dI_D/dV_D (log y-axis) |

##   Ques3 - ) Why the log plot?

The log plot shows the exponential behaviour as a straight line whose slope
depends on n, and it reveals the tiny currents at low V_D that look like zero
on the linear plot.
