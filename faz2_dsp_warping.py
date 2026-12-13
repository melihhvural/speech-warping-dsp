import parselmouth
from parselmouth.praat import call
import numpy as np

# Faz 1'de kaydettiğimiz temizlenmiş sesi yüklüyoruz
ses = parselmouth.Sound("orijinal_kayit.wav")

def sesi_donustur(dosya_adi, formant_orani=1.0, yeni_pitch_medyan=0.0, pitch_araligi=1.0, sure_carpani=1.0, ses_kazanci=1.0):
    """
    PSOLA ve Formant kaydırma kullanarak akustik özellikleri değiştirir.
    - formant_orani: > 1.0 ses yolunu kısaltır (ince/kadın/çocuk), < 1.0 uzatır (kalın/erkek)
    - yeni_pitch_medyan: Hedef F0 frekansı (Hz). 0.0 verilirse orijinal pitch korunur.
    - pitch_araligi: Tonlama dalgalanması (> 1.0 heyecanlı/mutlu, < 1.0 monoton/üzgün)
    - sure_carpani: < 1.0 hızlandırır, > 1.0 yavaşlatır (pitch değişmez)
    """
    donusmus = call(
        ses, "Change gender",
        75.0,               # Minimum pitch (Hz)
        600.0,              # Maximum pitch (Hz)
        formant_orani,      # Formant shift ratio (Gereksinim 6)
        yeni_pitch_medyan,  # Yeni medyan F0 (Gereksinim 4)
        pitch_araligi,      # Pitch range factor
        sure_carpani        # Duration factor (Gereksinim 5)
    )
    
    # Duygu dönüşümlerinde enerji (ses şiddeti) ayarı
    if ses_kazanci != 1.0:
        donusmus.values[:] = np.clip(donusmus.values * ses_kazanci, -1.0, 1.0)
        
    donusmus.save(dosya_adi, "WAV")
    print(f"Oluşturuldu -> {dosya_adi}")

print("Klasik DSP dönüşümleri başlatılıyor...")

# 1. Sadece Pitch Shifting (Süre ve formant sabit, sesi tizleştirme - Gereksinim 4)
sesi_donustur("1_pitch_ince.wav", formant_orani=1.0, yeni_pitch_medyan=210.0, sure_carpani=1.0)

# 2. Sadece Time-Scale Modification (Pitch sabit, %35 hızlandırma - Gereksinim 5)
sesi_donustur("2_hizli_konusma.wav", formant_orani=1.0, yeni_pitch_medyan=0.0, sure_carpani=0.65)

# 3. Cinsiyet Dönüşümü: Erkek -> Kadın (Formant + Pitch birlikte kaydırılır - Gereksinim 6 & 7)
sesi_donustur("3_cinsiyet_kadin.wav", formant_orani=1.18, yeni_pitch_medyan=215.0, pitch_araligi=1.15)

# 4. Yaş Dönüşümü: Çocuk ve Yaşlı Sesi (Gereksinim 8)
sesi_donustur("4a_yas_cocuk.wav", formant_orani=1.35, yeni_pitch_medyan=265.0, pitch_araligi=1.25, sure_carpani=0.95)
sesi_donustur("4b_yas_yasli.wav", formant_orani=0.94, yeni_pitch_medyan=130.0, pitch_araligi=0.75, sure_carpani=1.30)

# 5. Duygu Dönüşümleri: Mutlu, Üzgün, Sinirli (Gereksinim 9)
sesi_donustur("5a_duygu_mutlu.wav", formant_orani=1.04, yeni_pitch_medyan=185.0, pitch_araligi=1.45, sure_carpani=0.88, ses_kazanci=1.15)
sesi_donustur("5b_duygu_uzgun.wav", formant_orani=0.97, yeni_pitch_medyan=110.0, pitch_araligi=0.60, sure_carpani=1.30, ses_kazanci=0.75)
sesi_donustur("5c_duygu_sinirli.wav", formant_orani=1.06, yeni_pitch_medyan=175.0, pitch_araligi=1.35, sure_carpani=0.85, ses_kazanci=1.40)

print("\nTüm DSP ses dosyaları klasöre kaydedildi!")