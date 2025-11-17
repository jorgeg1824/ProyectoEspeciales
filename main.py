import os

from plots import plot_time_and_freq
from ecg_utils import (
    load_ecg_csv,
    generate_synthetic_ecg,
    bandpass_filter,
    notch_filter,
    compute_fft_magnitude,
)

def main():

    os.makedirs("../report/figures", exist_ok=True)

    fs = 300
    duration = 10.0

    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'ecg_sample.csv')

    if os.path.exists(csv_path):
        t, ecg = load_ecg_csv(csv_path, fs)
        print(f"Loaded ECG from {csv_path}")
    else:
        print("ecg_sample.csv no encontrado — generando señal sintética")
        t, ecg = generate_synthetic_ecg(duration=duration, fs=fs, hr=60)

    freqs, mag = compute_fft_magnitude(ecg, fs)

    lowcut = 0.5
    highcut = 40.0
    ecg_band = bandpass_filter(ecg, fs, lowcut, highcut, order=4)

    ecg_clean = notch_filter(ecg_band, fs, freq=50.0, Q=30)

    freqs_f, mag_f = compute_fft_magnitude(ecg_clean, fs)

    out_dir = os.path.join(os.path.dirname(__file__), '..', 'report', 'figures')
    os.makedirs(out_dir, exist_ok=True)

    plot_time_and_freq(t, ecg, freqs, mag, title_prefix='Original', out_path=os.path.join(out_dir, 'original.png'))
    plot_time_and_freq(t, ecg_clean, freqs_f, mag_f, title_prefix='Filtrada', out_path=os.path.join(out_dir, 'filtrada.png'))

    print("Figuras guardadas en report/figures")

if __name__ == '__main__':
    main()
