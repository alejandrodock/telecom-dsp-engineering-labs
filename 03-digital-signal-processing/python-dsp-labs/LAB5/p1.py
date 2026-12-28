import librosa.display
import matplotlib.pyplot as plt
import numpy as np

# Archivos de audio
archivo_wav_masculino = r"D:/DOCS UMSA/8VO SEM/ETN-1015 PROCESAMIENTO DE SEÑALES/LABOS 1_2025/LAB5/male2.wav"
archivo_wav_femenino = r"D:/DOCS UMSA/8VO SEM/ETN-1015 PROCESAMIENTO DE SEÑALES/LABOS 1_2025/LAB5/female2.wav"

# Cargar el archivo de voz masculina
audio_masculino, sr_masculino = librosa.load(archivo_wav_masculino, sr=None)

# Cargar el archivo de voz femenina
audio_femenino, sr_femenino = librosa.load(archivo_wav_femenino, sr=None)

# Ajustar ambas señales al mismo tamaño (recortando)
longitud_minima = min(len(audio_masculino), len(audio_femenino))
audio_masculino = audio_masculino[:longitud_minima]
audio_femenino = audio_femenino[:longitud_minima]

# ---- (a) Autocorrelación de la voz masculina ----
fft_audio_masculino = np.fft.rfft(audio_masculino)
potencia_espectral_masculino = np.abs(fft_audio_masculino) ** 2
autocorrelacion_masculina = np.fft.irfft(potencia_espectral_masculino)

# Gráfico para autocorrelación de la voz masculina
plt.figure(figsize=(12, 6))
plt.plot(autocorrelacion_masculina, color="blue", linestyle="--", linewidth=2)
plt.title("Autocorrelación de Voz Masculina (usando FFT)", fontsize=16, fontweight='bold', color='navy')
plt.xlabel("Lags", fontsize=14, color='darkblue')
plt.ylabel("Amplitud", fontsize=14, color='darkblue')
plt.grid(True, linestyle=":", linewidth=0.8, alpha=0.7)
plt.show()

# ---- (b) Autocorrelación de la voz femenina ----
fft_audio_femenino = np.fft.rfft(audio_femenino)
potencia_espectral_femenino = np.abs(fft_audio_femenino) ** 2
autocorrelacion_femenina = np.fft.irfft(potencia_espectral_femenino)

# Gráfico para autocorrelación de la voz femenina
plt.figure(figsize=(12, 6))
plt.plot(autocorrelacion_femenina, color="deeppink", linestyle="-.", linewidth=2)
plt.title("Autocorrelación de Voz Femenina (usando FFT)", fontsize=16, fontweight='bold', color='darkred')
plt.xlabel("Lags", fontsize=14, color='firebrick')
plt.ylabel("Amplitud", fontsize=14, color='firebrick')
plt.grid(True, linestyle=":", linewidth=0.8, alpha=0.7)
plt.show()

# ---- (c) Correlación cruzada entre la voz masculina y femenina ----
correlacion_cruzada = np.fft.irfft(np.conj(fft_audio_masculino) * fft_audio_femenino)

# Gráfico de correlación cruzada (masculina → femenina)
plt.figure(figsize=(12, 6))
plt.plot(correlacion_cruzada, color="darkgreen", linewidth=2)
plt.title("Correlación Cruzada entre Voz Masculina y Femenina (usando FFT)", fontsize=16, fontweight='bold', color='green')
plt.xlabel("Lags", fontsize=14, color='darkgreen')
plt.ylabel("Amplitud", fontsize=14, color='darkgreen')
plt.grid(True, linestyle=":", linewidth=0.8, alpha=0.7)
plt.show()

# ---- (d) Correlación cruzada entre la voz femenina y masculina ----
correlacion_cruzada_inversa = np.fft.irfft(np.conj(fft_audio_femenino) * fft_audio_masculino)

# Gráfico de correlación cruzada (femenina → masculina)
plt.figure(figsize=(12, 6))
plt.plot(correlacion_cruzada_inversa, color="purple", linewidth=2)
plt.title("Correlación Cruzada entre Voz Femenina y Masculina (usando FFT)", fontsize=16, fontweight='bold', color='purple')
plt.xlabel("Lags", fontsize=14, color='indigo')
plt.ylabel("Amplitud", fontsize=14, color='indigo')
plt.grid(True, linestyle=":", linewidth=0.8, alpha=0.7)
plt.show()