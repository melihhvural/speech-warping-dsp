import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import sounddevice as sd
import soundfile as sf

# 1. Mikrofondan 4 saniyelik ses kaydı (Gereksinim 1)
fs = 22050  # Örnekleme frekansı (Sampling rate - Hz)
sure = 4    # Saniye
print("Kayıt başlıyor... Mikrofona konuşun (4 saniye)...")
ses = sd.rec(int(sure * fs), samplerate=fs, channels=1, dtype='float32')
sd.wait()   # Kaydın bitmesini bekle
print("Kayıt tamamlandı! İşleniyor...")

y = ses.flatten()  # Tek boyutlu diziye (1D array) çevir

# 2. Ön İşleme: Sessizlik Kırpma ve Normalizasyon (Gereksinim 2)
y_trimmed, _ = librosa.effects.trim(y, top_db=25)  # Baş ve sondaki sessizliği kes
y_norm = librosa.util.normalize(y_trimmed)         # Genliği [-1, 1] aralığına çek
sf.write("orijinal_kayit.wav", y_norm, fs)         # Klasöre .wav olarak kaydet

# 3. Özellik Çıkarımı: Pitch (F0) ve Mel-Spektrogram (Gereksinim 3)
f0, voiced_flag, _ = librosa.pyin(y_norm, fmin=65, fmax=500, sr=fs)
S = librosa.feature.melspectrogram(y=y_norm, sr=fs, n_mels=128)
S_dB = librosa.power_to_db(S, ref=np.max)

print(f"Kırpılmış Ses Süresi: {len(y_norm)/fs:.2f} sn")
print(f"Ortalama Temel Frekans (F0): {np.nanmean(f0):.1f} Hz")

# 4. Görselleştirme: Dalga Formu, F0 ve Spektrogram (Gereksinim 15)
fig, ax = plt.subplots(3, 1, figsize=(10, 8), sharex=True)

librosa.display.waveshow(y_norm, sr=fs, ax=ax[0])
ax[0].set_title("Zaman Domeni - Normalize Dalga Formu (Waveform)")

times = librosa.times_like(f0, sr=fs)
ax[1].plot(times, f0, color='red', linewidth=2, label='F0 (Pitch)')
ax[1].set_ylabel("Frekans (Hz)")
ax[1].set_title("Temel Frekans (F0 / Pitch) Değişimi")
ax[1].legend()

img = librosa.display.specshow(S_dB, x_axis='time', y_axis='mel', sr=fs, ax=ax[2])
ax[2].set_title("Mel-Spektrogram (dB)")
fig.colorbar(img, ax=ax[2], format="%+2.0f dB")

plt.tight_layout()
plt.show()