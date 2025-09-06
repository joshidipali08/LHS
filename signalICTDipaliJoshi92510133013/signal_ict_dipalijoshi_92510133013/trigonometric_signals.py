import numpy as np
import matplotlib.pyplot as plt

# Sine wave function
def sine_wave(A, f, phi, t):
    return A * np.sin(2*np.pi*f*t + phi)  
 # Formula: A·sin(2πft + φ)

# Cosine wave function
def cosine_wave(A, f, phi, t):
    return A * np.cos(2*np.pi*f*t + phi)  
 # Formula: A·cos(2πft + φ)

# Exponential signal function
def exponential_signal(A, a, t):
    return A * np.exp(a*t)
  # Formula: A·e^(at)


# Example usage
t = np.linspace(0, 1, 500)  # Time from 0 to 1 sec, 500 points
a = sine_wave(1, 5, 0, t)       # Sine wave
b = cosine_wave(1, 5, 0, t)     # Cosine wave
c = exponential_signal(1, 2, t) # Exponential signal

# Plot signals
plt.subplot(3,1,1)
plt.plot(t, a); plt.title("Sine Wave_13")

plt.subplot(3,1,2)
plt.plot(t, b); plt.title("Cosine Wave_13")

plt.subplot(3,1,3)
plt.plot(t, c); plt.title("Exponential Signal_13")

plt.tight_layout()
plt.show()
