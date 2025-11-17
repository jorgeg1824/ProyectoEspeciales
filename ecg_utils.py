import numpy as np
import pandas as pd
from scipy.fft import fft, fftfreq
from scipy.signal import butter, filtfilt, iirnotch

def load_ecg_csv(path, fs):

    df = pd.read_csv(path)

    if 'voltage' in df.columns:
        ecg = df['voltage'].values
    else:
        ecg = df.iloc[:, 0].values
    
    n = len(ecg)
    t = np.arange(n) / fs

    return t, ecg

def generate_synthetic_ecg(duration=10.0, fs=300, hr=60):

    n = int(duration * fs)
    t = np.linspace(0, duration, n, endpoint=False)

    beat_period = 60.0 / hr
    ecg = np.zeros_like(t)

    for i in range(int(np.ceil(duration / beat_period))):

        center = i * beat_period + 0.2 

        qrs = np.exp(-((t - center) ** 2) / (2 * (0.03 ** 2))) * 1.0
        p = 0.15 * np.exp(-((t - (center - 0.18)) ** 2) / (2 * (0.04 ** 2)))
        T = 0.25 * np.exp(-((t - (center + 0.25)) ** 2) / (2 * (0.08 ** 2)))

        ecg += qrs + p + T

    noise = 0.02 * np.random.rand(n)
    mains = 0.05 * np.sin(2 * np.pi * 50.0 * t)
    ecg = ecg + noise + mains

    return t, ecg

def compute_fft_magnitude(signal, fs):

    n = len(signal)
    yf = fft(signal)
    xf = fftfreq(n, 1 / fs)

    idx = xf >= 0

    return xf[idx], np.abs(yf[idx]) / n

def butter_bandpass(lowcut, highcut, fs, order=4):

    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')

    return b, a

def bandpass_filter(data, fs, lowcut, highcut, order=4):

    b, a = butter_bandpass(lowcut, highcut, fs, order=order)
    y = filtfilt(b, a, data)

    return y

def notch_filter(data, fs, freq=50.0, Q=30.0):

    b, a = iirnotch(w0=freq / (fs / 2), Q=Q)
    y = filtfilt(b, a, data)

    return y
