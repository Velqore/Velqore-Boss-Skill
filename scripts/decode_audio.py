#!/usr/bin/env python3
"""Decode the sound of a video: words with times, how each voice is performed, music pulse, hits, sync with the cuts.

    python3 decode_audio.py clip.mp4 out_dir [--lang hi] [--model large-v3-turbo] [--model-dir DIR]

Writes out_dir/audio.json. Describes a performance (pitch, range, pace, energy) so a stock or
synthetic voice can be CAST to it. It does not copy anybody's voice.
Needs: ffmpeg, numpy, scipy, praat-parselmouth. Words need faster-whisper (set HF_HUB_DISABLE_XET=1 behind strict proxies).
"""
import argparse, json, os, re, subprocess
import numpy as np
from scipy.signal import butter, sosfiltfilt, find_peaks
SR = 16000

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()

def words(x, a):
    try: from faster_whisper import WhisperModel
    except ImportError: print('no faster-whisper: words skipped'); return []
    m = WhisperModel(a.model, device='cpu', compute_type='int8', cpu_threads=4, download_root=a.model_dir)
    S, inf = m.transcribe(x, language=a.lang, word_timestamps=True, vad_filter=True, beam_size=5, condition_on_previous_text=False)
    return [dict(start=round(s.start, 2), end=round(s.end, 2), text=s.text.strip(), sure=round(float(np.exp(s.avg_logprob)), 2), words=[[w.word.strip(), round(w.start, 2), round(w.end, 2)] for w in s.words or []]) for s in S]

def voice(x, a, b):
    import parselmouth as pm
    y = x[int(a * SR):int(b * SR)]
    if len(y) < SR * .12: return None
    s = pm.Sound(y.astype(np.float64), SR); f = s.to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=600).selected_array['frequency']; f = f[f > 0]
    if len(f) < 6: return None
    fm = s.to_formant_burg(max_number_of_formants=5, maximum_formant=5500); t = np.arange(.05, len(y) / SR - .05, .03); F2 = [fm.get_value_at_time(2, q) for q in t]; F3 = [fm.get_value_at_time(3, q) for q in t]
    lo, md, hi = np.percentile(f, [10, 50, 90]); return dict(pitch=round(float(md)), low=round(float(lo)), high=round(float(hi)), range_semitones=round(float(12 * np.log2(hi / lo)), 1), level_db=round(float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 1), body=round(float(np.nanmedian(F2) + np.nanmedian(F3))))

def pulse(x):
    """tempo from the onset curve"""
    h = 160; n = len(x) // h; e = np.log(np.abs(np.fft.rfft(np.stack([x[i * h:i * h + 512] * np.hanning(512) for i in range(n - 4)]))) + 1e-3); o = np.maximum(0, np.diff(e, axis=0)).mean(1); o = o - np.convolve(o, np.ones(40) / 40, 'same'); o = np.maximum(o, 0); a = np.correlate(o, o, 'full')[len(o) - 1:]; L = np.arange(30, 120); w = a[L] * np.exp(-.5 * (np.log2(60 / (L * h / SR) / 110) / .8) ** 2); k = L[np.argmax(w)]; return o, round(60 / (k * h / SR), 1), round(float(a[k] / a[0]), 2)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('video'); ap.add_argument('out'); ap.add_argument('--lang'); ap.add_argument('--model', default='large-v3-turbo'); ap.add_argument('--model-dir'); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    x = load(a.video); S = words(x, a)
    for s in S:
        v = voice(x, s['start'], s['end']); n = sum(max(1, len(re.findall(r'[aeiouAEIOU\u0904-\u0914\u093e-\u094c]+', w[0]))) for w in s['words']); d = max(.2, s['end'] - s['start']); s['voice'] = v; s['words_per_second'] = round(len(s['words']) / d, 1)
    o, bpm, conf = pulse(x); t = (np.arange(len(o)) + 1) * 160 / SR; pk, _ = find_peaks(o, height=np.percentile(o, 98.5), distance=12); hits = [round(float(t[i]), 2) for i in pk]
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', a.video, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = lambda k: float(re.findall(k + r':\s+(-?[\d.]+)', r)[-1])
    lo = sosfiltfilt(butter(4, 150, 'low', fs=SR, output='sos'), x); R = dict(loudness_lufs=g('I'), loudness_range=g('LRA'), true_peak_db=g('Peak'), tempo_bpm=bpm, tempo_confidence=conf, bass_share=round(float((lo ** 2).mean() / (x ** 2).mean()), 2), speech_share=round(sum(s['end'] - s['start'] for s in S) / (len(x) / SR), 2), hits=hits)
    q = 0.05; env = np.array([np.sqrt((x[int(i * q * SR):int((i + 1) * q * SR)] ** 2).mean()) for i in range(int(len(x) / SR / q))]); qt = env < 10 ** (-42 / 20); R['near_silences'] = [[round(float(s * q), 2), round(float(e * q), 2)] for s, e in zip(*[np.where(np.diff(np.r_[0, qt.astype(int), 0]) == k)[0] for k in (1, -1)]) if (e - s) * q >= .12]
    m = os.path.join(a.out, 'measured.json')
    if os.path.exists(m):
        C = [s['start'] for s in json.load(open(m))['shots'][1:]]; H = np.array(hits) if hits else np.array([-9]); R['cuts_on_a_hit'] = round(sum(float(np.abs(H - c).min()) < .09 for c in C) / max(1, len(C)), 2)
    json.dump(dict(**R, lines=S), open(a.out + '/audio.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps({k: v for k, v in R.items() if k != 'hits'})); [print(s['start'], s['end'], s['text'], s['voice'] and (s['voice']['pitch'], s['voice']['range_semitones'], s['voice']['body']), s['words_per_second'], 'w/s') for s in S]
if __name__ == '__main__': main()
