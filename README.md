# Speech Warping & Acoustic Manipulation (DSP)

A Digital Signal Processing (DSP) project implemented in Python to analyze speech signals and perform time-scale, pitch, and formant modifications (age, gender, speaking rate, and emotion transformations).

## 🛠️ Technologies & Libraries
* **Language:** Python
* **DSP & Audio Processing:** Parselmouth (Praat), NumPy

## 📂 Project Structure
* `faz1_analiz.py` — Fundamental frequency ($F_0$), formant, and spectral analysis of the input speech signal.
* `faz2_dsp_warping.py` — Time-domain and frequency-domain warping pipeline generating modified speech outputs (`pitch`, `duration`, `formant ratio`, and energy scaling).
* `*.wav` — Original reference recording and synthesized output samples across different vocal profiles.

## 🚀 How to Run
1. Install required libraries:
   - `pip install praat-parselmouth numpy`
2. Run the warping pipeline:
   - `python faz2_dsp_warping.py`
