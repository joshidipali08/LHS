# signal_ICT_DipaliJoshi_92510133013/unitary_signals.py

import numpy as np
import matplotlib.pyplot as plt


def unit_step(length: int, step_at: int = 0, plot: bool = True) -> np.ndarray:
    """
    Generate a discrete unit step signal u[n].

    Parameters:
        length (int): Number of samples (0 to length-1).
        step_at (int): Index where the step starts. Before this → 0, after → 1.
        plot (bool): If True, plot the signal.

    Returns:
        np.ndarray: Array of 0s and 1s.
    """
    n = np.arange(length)  # sample indices: 0,1,2,...,length-1
    signal = np.where(n >= step_at, 1.0, 0.0)  # step definition

    if plot:
        plt.figure()
        plt.stem(n, signal, use_line_collection=True)
        plt.title(f'Unit Step (length={length}, step_at={step_at})')
        plt.xlabel('n (samples)')
        plt.ylabel('u[n]')
        plt.grid(True)
        plt.show()

    return signal


def unit_impulse(length: int, index: int = 0, plot: bool = True) -> np.ndarray:
    """
    Generate a discrete unit impulse signal δ[n].

    Parameters:
        length (int): Number of samples.
        index (int): Location where impulse = 1 (else 0).
        plot (bool): If True, plot the signal.

    Returns:
        np.ndarray: Array with one '1' at the given index.
    """
    n = np.arange(length)
    signal = np.zeros(length, dtype=float)
    if 0 <= index < length:
        signal[index] = 1.0  # impulse at given index

    if plot:
        plt.figure()
        plt.stem(n, signal, use_line_collection=True)
        plt.title(f'Unit Impulse (length={length}, index={index})')
        plt.xlabel('n (samples)')
        plt.ylabel('δ[n]')
        plt.grid(True)
        plt.show()

    return signal


def ramp_signal(length: int, start: float = 0.0, slope: float = 1.0, plot: bool = True) -> np.ndarray:
    """
    Generate a discrete ramp signal r[n] = start + slope * n.

    Parameters:
        length (int): Number of samples.
        start (float): Initial value at n=0.
        slope (float): Increase per sample.
        plot (bool): If True, plot the signal.

    Returns:
        np.ndarray: Ramp values.
    """
    n = np.arange(length)
    signal = start + slope * n.astype(float)

    if plot:
        plt.figure()
        plt.stem(n, signal, use_line_collection=True)
        plt.title(f'Ramp Signal (length={length}, start={start}, slope={slope})')
        plt.xlabel('n (samples)')
        plt.ylabel('r[n]')
        plt.grid(True)
        plt.show()

    return signal
