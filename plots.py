import matplotlib.pyplot as plt
import numpy as np

def plot_time_and_freq(t, signal, freqs, mag, title_prefix='Signal', out_path=None):
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    axes[0].plot(t, signal)
    axes[0].set_title(f"{title_prefix} en el dominio del tiempo")
    axes[0].set_xlabel('Tiempo (s)')
    axes[0].set_ylabel('Amplitud')

    axes[1].plot(freqs, mag)
    axes[1].set_xlim(0, 100)
    axes[1].set_title(f"Espectro de frecuencias ({title_prefix})")
    axes[1].set_xlabel('Frecuencia (Hz)')
    axes[1].set_ylabel('Magnitud')

    plt.tight_layout()
    if out_path:
        plt.savefig(out_path, dpi=150)
    plt.show()
    