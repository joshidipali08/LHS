import numpy as np
import matplotlib.pyplot as plt

# Shift signal by k units
def time_shift(signal, k):
    return np.roll(signal, k)   # rolls elements by k places

# Scale signal in time by factor k
def time_scale(signal, k):
    return signal[::k]          # take every k-th sample

# Add two signals
def signal_addition(signal1, signal2):
    return signal1 + signal2    # point-wise addition

# Multiply two signals
def signal_multiplication(signal1, signal2):
    return signal1 * signal2    # point-wise multiplication


# --- Example usage ---
n = np.arange(0, 10)          # time index
x = np.sin(0.5*np.pi*n)       # sample signal 1
y = np.cos(0.5*np.pi*n)       # sample signal 2

# Operations
shifted = time_shift(x, 2)
scaled  = time_scale(x, 2)
added   = signal_addition(x, y)
multiplied = signal_multiplication(x, y)

# Plot results
plt.figure(); plt.stem(n, x); plt.title("Original Signal_13")
plt.figure(); plt.stem(n, shifted); plt.title("Time Shifted Signal_13")
plt.figure(); plt.stem(n[:len(scaled)], scaled); plt.title("Time Scaled Signal_13")
plt.figure(); plt.stem(n, added); plt.title("Signal Addition_13")
plt.figure(); plt.stem(n, multiplied); plt.title("Signal Multiplication_13")
plt.show()
