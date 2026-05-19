# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# load dataset
df = pd.read_csv("data/AirfoilSelfNoise.csv")

# show first rows
df.head()

# %%
df.shape

# %%
df.columns

# %%
df.info()

# %%
df.describe()

# %%
plt.scatter(df['f'], df['SSPL'])

plt.title("Frequency vs Sound Pressure Level")
plt.xlabel("Frequency (Hz)")
plt.ylabel("SSPL (dB)")

plt.savefig("outputs/frequency_vs_spl.png")

plt.show()



# %%
plt.figure(figsize=(10,5))

plt.scatter(df['U_infinity'], df['SSPL'])

plt.title("Velocity vs Sound Pressure Level (SPL)")
plt.xlabel("Velocity (U∞)")
plt.ylabel("SSPL (dB)")

plt.savefig("outputs/velocity_vs_spl.png")

plt.show()

# %%
plt.figure(figsize=(10,5))

plt.scatter(df['c'], df['SSPL'])

plt.title("Chord Length vs Sound Pressure Level (SPL)")
plt.xlabel("Chord Length")
plt.ylabel("SSPL (dB)")

plt.savefig("outputs/chord_vs_spl.png")

plt.show()

# %%
plt.figure(figsize=(10,5))

plt.scatter(df['alpha'], df['SSPL'])

plt.title("Angle of Attack vs Sound Pressure Level (SPL)")
plt.xlabel("Angle of Attack")
plt.ylabel("SSPL (dB)")

plt.savefig("outputs/angle_vs_spl.png")

plt.show()

# %%
plt.figure(figsize=(10,5))

plt.hist(df['SSPL'], bins=30)

plt.title("Distribution of Sound Pressure Level (SPL)")
plt.xlabel("SSPL (dB)")
plt.ylabel("Frequency")

plt.savefig("outputs/spl_distribution.png")

plt.show()

# %%
import seaborn as sns

plt.figure(figsize=(8,6))

sns.heatmap(df.corr(), annot=True)

plt.title("Correlation Heatmap of SPL Variables")

plt.savefig("outputs/correlation_heatmap.png")

plt.show()

# %%
plt.figure(figsize=(10,5))

plt.plot(df['f'], df['SSPL'])

plt.title("Sound Pressure Level Attenuation Across Frequency")
plt.xlabel("Frequency")
plt.ylabel("SSPL (dB)")

plt.savefig("outputs/attenuation_trend.png")

plt.show()

# %%
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os
from IPython.display import Image

os.makedirs("outputs", exist_ok=True)

# %%
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

df = pd.read_csv("data/AirfoilSelfNoise.csv")

df.head()
df.columns

df1 = df.iloc[::10].sort_values(by='f')

x = df1['f'].values
y = df1['SSPL'].values

# %%
df1 = df.iloc[::10].sort_values(by='f')

x = df1['f'].values
y = df1['SSPL'].values

fig, ax = plt.subplots(figsize=(8,4))

ax.set_xlim(x.min(), x.max())
ax.set_ylim(y.min(), y.max())

line, = ax.plot([], [], lw=2)

def update(i):
    line.set_data(x[:i], y[:i])
    return line,

ani1 = animation.FuncAnimation(
    fig,
    update,
    frames=150,   # IMPORTANT: SMALL FRAME COUNT
    interval=20,
    blit=False
)

ani1.save("outputs/freq_anim.gif", writer="pillow", fps=15)
plt.close()

# %%
df2 = df.iloc[::10].sort_values(by='U_infinity')

x = df2['U_infinity'].values
y = df2['SSPL'].values

fig, ax = plt.subplots(figsize=(8,4))

ax.set_title("Velocity vs SSPL Animation")
ax.set_xlabel("Velocity (U∞)")
ax.set_ylabel("SSPL (dB)")

ax.set_xlim(x.min(), x.max())
ax.set_ylim(y.min(), y.max())

line, = ax.plot([], [], lw=2)

def update(i):
    line.set_data(x[:i], y[:i])
    return line,

ani2 = animation.FuncAnimation(
    fig,
    update,
    frames=150,      # FAST
    interval=20,
    blit=False
)

ani2.save("outputs/velocity_animation.gif", writer="pillow", fps=15)
plt.close()

# %%
df3 = df.iloc[::10].sort_values(by='alpha')

x = df3['alpha'].values
y = df3['SSPL'].values

fig, ax = plt.subplots(figsize=(8,4))

ax.set_title("Angle of Attack vs SSPL Animation")
ax.set_xlabel("Angle of Attack (α)")
ax.set_ylabel("SSPL (dB)")

ax.set_xlim(x.min(), x.max())
ax.set_ylim(y.min(), y.max())

line, = ax.plot([], [], lw=2)

def update(i):
    line.set_data(x[:i], y[:i])
    return line,

ani3 = animation.FuncAnimation(
    fig,
    update,
    frames=150,
    interval=20,
    blit=False
)

ani3.save("outputs/angle_animation.gif", writer="pillow", fps=15)
plt.close()