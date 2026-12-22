"""Génère voix/<id>.mp3 pour chaque phrase de voix/phrases.csv avec Piper (voix fr_FR-siwis-medium, CC BY 4.0).
Ne refait que les phrases nouvelles ou modifiées (mémoire : voix/piper-cache.json).
Usage : python tools/gen_voix.py <modele.onnx>"""
import csv, io, json, os, re, sys, wave
import numpy as np, lameenc
try:
    from piper_tts import PiperVoice, SynthesisConfig
except ImportError:
    from piper import PiperVoice, SynthesisConfig

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOIX = os.path.join(ROOT, 'voix')
CACHE = os.path.join(VOIX, 'piper-cache.json')

# Les mots découpés en syllabes (méthode) : on les fait prononcer syllabe par syllabe.
SYLL = re.compile(r"\b(qua-tre-dou-bles|ron-on-on-de|blan-che|sou-ris|la-pin|pou-let|et-croche)\b", re.I)
def for_tts(t):
    t = SYLL.sub(lambda m: ', '.join(m.group(0).split('-')), t)
    return t.replace('…', '...')

def to_mp3(x, rate):
    # on retire les silences du début et de la fin, on règle le volume (crête à -2 dB), petit fondu de fin
    env = np.abs(x); thr = env.max() * 0.02 if env.size else 0
    idx = np.where(env > thr)[0]
    if idx.size: x = x[max(0, idx[0] - rate//100): idx[-1] + rate//40]
    if x.size and np.abs(x).max() > 0: x = x / np.abs(x).max() * 32767 * 10**(-2/20)
    f = min(len(x), rate//50); x[len(x)-f:] *= np.linspace(1, 0, f)
    enc = lameenc.Encoder(); enc.set_bit_rate(64); enc.set_in_sample_rate(rate); enc.set_channels(1); enc.set_quality(2)
    return enc.encode(x.astype(np.int16).tobytes()) + enc.flush()

def main(model):
    voice = PiperVoice.load(model)
    cfg = SynthesisConfig(length_scale=1.1, noise_scale=0.6, noise_w_scale=0.8)
    cfg_fast = SynthesisConfig(length_scale=0.72, noise_scale=0.6, noise_w_scale=0.8)
    cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
    rows = list(csv.reader(open(os.path.join(VOIX, 'phrases.csv'), encoding='utf-8-sig'), delimiter=';'))[1:]
    done = 0
    for row in rows:
        if len(row) < 2: continue
        fname, text = row[0].strip(), ';'.join(row[1:]).strip()
        out = os.path.join(VOIX, fname)
        fast = fname.startswith('syl-')            # syllabes du rythme : dites vite, pour tenir dans une croche
        key = text + ('@rapide' if fast else '')
        if cache.get(fname) == key and os.path.exists(out): continue
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as wf: voice.synthesize_wav(for_tts(text), wf, syn_config=cfg_fast if fast else cfg)
        buf.seek(0)
        with wave.open(buf, 'rb') as wf: rate = wf.getframerate(); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32)
        open(out, 'wb').write(to_mp3(x, rate))
        cache[fname] = key; done += 1
        print('ok', fname)
    # les phrases retirées du jeu : on supprime leur fichier
    keep = {r[0].strip() for r in rows if r}
    for f in list(cache):
        if f not in keep:
            cache.pop(f)
            if os.path.exists(os.path.join(VOIX, f)): os.remove(os.path.join(VOIX, f))
    json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print(done, 'phrases générées')

if __name__ == '__main__':
    main(sys.argv[1])
