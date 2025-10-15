# fourier_simulacion.py
# Autor: Jessica del rocio enriquez zamora
# Objetivo: Simular señales básicas y analizarlas en frecuencia con FFT.

import os
import numpy as np
import matplotlib.pyplot as plt

# ---------------- Parámetros de muestreo ----------------
fs = 1000.0      # Hz
T  = 1.0         # s
N  = int(fs*T)   # muestras
t  = np.arange(N)/fs

out_dir = "fourier_outputs"
os.makedirs(out_dir, exist_ok=True)

# ---------------- Señales en el tiempo ------------------
f0 = 50.0
x_sine = np.sin(2*np.pi*f0*t)               # Senoidal

n0 = int(0.2*fs)
x_step = (np.arange(N) >= n0).astype(float) # Escalón u[t-0.2]

width  = int(0.1*fs)
center = int(0.5*fs)
x_rect = np.zeros(N); x_rect[center-width//2:center+width//2] = 1.0  # Pulso

# Visualización en tiempo
fig = plt.figure(figsize=(10,6))
plt.subplot(3,1,1); plt.plot(t, x_sine); plt.title("Senoidal"); plt.xlabel("t [s]"); plt.ylabel("x(t)"); plt.xlim(0,0.1)
plt.subplot(3,1,2); plt.plot(t, x_step); plt.title("Escalón u(t-0.2)"); plt.xlabel("t [s]"); plt.ylabel("x(t)")
plt.subplot(3,1,3); plt.plot(t, x_rect); plt.title("Pulso rectangular"); plt.xlabel("t [s]"); plt.ylabel("x(t)")
fig.tight_layout(); fig.savefig(os.path.join(out_dir,"tiempo_senales.png"), dpi=150); plt.close(fig)

# ---------------- FFT utilidad --------------------------
def fft_mag_phase(x, fs):
    X = np.fft.fft(x)
    f = np.fft.fftfreq(len(x), d=1/fs)
    Xs, fs_axis = np.fft.fftshift(X), np.fft.fftshift(f)
    mag = np.abs(Xs); phase = np.unwrap(np.angle(Xs))
    return fs_axis, mag, phase

def save_plot(x, y, title, xlabel, ylabel, name):
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(10,4)); plt.plot(x, y); plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
    fig.tight_layout(); fig.savefig(os.path.join(out_dir, name), dpi=150); plt.close(fig)

# ---------------- FFT de cada señal ---------------------
for name, x in [("senoidal", x_sine), ("escalon", x_step), ("pulso", x_rect)]:
    faxis, mag, phase = fft_mag_phase(x, fs)
    save_plot(faxis, mag,   f"|X(f)| - {name}", "f [Hz]", "|X|", f"fft_mag_{name}.png")
    save_plot(faxis, phase, f"Fase - {name}",   "f [Hz]", "fase [rad]", f"fft_phase_{name}.png")

# ---------------- Propiedades de Fourier ----------------
# 1) Linealidad
a, b = 0.6, -0.8
x_lin = a*x_sine + b*x_rect
X_lin_direct = np.fft.fft(x_lin)
X_lin_expected = a*np.fft.fft(x_sine) + b*np.fft.fft(x_rect)
mse = np.mean(np.abs(np.fft.fftshift(X_lin_direct - X_lin_expected))**2).real

# 2) Desplazamiento en el tiempo (cambio en fase)
t0 = 0.05
x_shift = np.roll(x_sine, int(t0*fs))
f_shift, M_shift, P_shift = fft_mag_phase(x_shift, fs)
save_plot(f_shift, P_shift, "Desplazamiento temporal: fase x(t-t0)", "f [Hz]", "fase [rad]", "desplazamiento_fase_comparacion.png")

# 3) Escalamiento en frecuencia (remuestreo simple)
def resample_by_factor(x, a):
    n = np.arange(len(x), dtype=float)
    return np.interp(a*n, np.arange(len(x), dtype=float), x, left=0, right=0)

x_scaled = resample_by_factor(x_sine, 2.0)  # comprime en tiempo ⇒ espectro más ancho
f_sc, M_sc, _ = fft_mag_phase(x_scaled, fs)
save_plot(f_sc, M_sc, "Escalamiento en frecuencia |FFT{x(2t)}|", "f [Hz]", "|X|", "escalamiento_frecuencia_comparacion.png")

# Comparativo tiempo vs frecuencia (senoidal)
f_s, M_s, _ = fft_mag_phase(x_sine, fs)
fig = plt.figure(figsize=(10,6))
plt.subplot(2,1,1); plt.plot(t, x_sine); plt.title("Senoidal en tiempo"); plt.xlabel("t [s]"); plt.ylabel("x(t)"); plt.xlim(0,0.1)
plt.subplot(2,1,2); plt.plot(f_s, M_s); plt.title("Senoidal: |X(f)|"); plt.xlabel("f [Hz]"); plt.ylabel("|X|")
fig.tight_layout(); fig.savefig(os.path.join(out_dir, "senoidal_tiempo_vs_frecuencia.png"), dpi=150); plt.close(fig)

print("=== Verificaciones rápidas ===")
print(f"Linealidad - MSE espectral: {mse:.3e}")
print("Figuras en:", os.path.abspath(out_dir))
