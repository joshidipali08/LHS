import numpy as np
import matplotlib.pyplot as plt

name = "dipali joshi"  # your name

# 1.1. Unit Step Signal
n = np.arange(20)           # discrete indices 0..19
unit_step = np.ones(20)     # all ones
plt.stem(n, unit_step)      # no use_line_collection
plt.title(f"{name} - Unit Step Signal")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

# 1.2. Unit Impulse Signal
unit_impulse = np.zeros(20)
unit_impulse[0] = 1         # impulse at n=0
plt.stem(n, unit_impulse)   # no use_line_collection
plt.title(f"{name} - Unit Impulse Signal")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

#2

# Time vector from 0 to 1 second, 500 points
t = np.linspace(0, 1, 500)

# Sine wave: amplitude=2, frequency=5 Hz, phase=0
A = 2
f = 5
phi = 0
sine_wave = A * np.sin(2 * np.pi * f * t + phi)

# Plot the sine wave
plt.plot(t, sine_wave)
plt.title(f"{name} - Sine Wave (A={A}, f={f}Hz)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

#3
import numpy as np
import matplotlib.pyplot as plt

name = "dipali joshi"  # your name

# Time vector and sine wave
t = np.linspace(0, 1, 500)
A = 2
f = 5
phi = 0
sine_wave = A * np.sin(2 * np.pi * f * t + phi)

# Time shift by +5 samples
k = 5
shifted_sine = np.concatenate((np.zeros(k), sine_wave))  # shift right

# Adjust time axis for shifted sine
dt = t[1] - t[0]  # time step
t_shifted = np.arange(len(shifted_sine)) * dt

# Plot both original and shifted sine waves
plt.figure()
plt.plot(t, sine_wave, label="Original Sine")
plt.plot(t_shifted, shifted_sine, label=f"Shifted Sine (+{k})")
plt.title(f"{name} - Original and Shifted Sine Wave")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.show()


##4
import numpy as np
import matplotlib.pyplot as plt

name = "dipali joshi"  # your name

# Length of signals
n = np.arange(20)

# Unit step signal
unit_step = np.ones(20)

# Ramp signal
ramp = n  # 0,1,2,...,19

# Addition of unit step and ramp
added_signal = unit_step + ramp

# Plot the result
plt.stem(n, added_signal)
plt.title(f"{name} - Addition of Unit Step and Ramp")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()


##5
import numpy as np
import matplotlib.pyplot as plt

name = "dipali joshi"  # your name

# Time vector
t = np.linspace(0, 1, 500)

# Parameters
A = 2   # amplitude
f = 5   # frequency
phi = 0 # phase

# Sine and cosine waves
sine_wave = A * np.sin(2 * np.pi * f * t + phi)
cosine_wave = A * np.cos(2 * np.pi * f * t + phi)

# Multiply sine and cosine (point-wise)
multiplied = sine_wave * cosine_wave

# Plot the result
plt.plot(t, multiplied)
plt.title(f"{name} - Multiplication of Sine and Cosine")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()
