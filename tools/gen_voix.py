"""Génère voix/<id>.mp3 pour chaque phrase de voix/phrases.csv avec Piper (voix fr_FR-siwis-medium, CC BY 4.0).
Ne refait que les phrases nouvelles ou modifiées (mémoire : voix/piper-cache.json).
Usage : python tools/gen_voix.py <modele.onnx>"""
import csv, json, os, re, subprocess, sys, tempfile, wave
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

def main(model):
    voice = PiperVoice.load(model)
    cfg = SynthesisConfig(length_scale=1.1, noise_scale=0.6, noise_w_scale=0.8)
    cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
    rows = list(csv.reader(open(os.path.join(VOIX, 'phrases.csv'), encoding='utf-8-sig'), delimiter=';'))[1:]
    done = 0
    for row in rows:
        if len(row) < 2: continue
        fname, text = row[0].strip(), ';'.join(row[1:]).strip()
        out = os.path.join(VOIX, fname)
        if cache.get(fname) == text and os.path.exists(out): continue
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp: wav = tmp.name
        with wave.open(wav, 'wb') as wf: voice.synthesize_wav(for_tts(text), wf, syn_config=cfg)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-af',
            'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
            'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=out:st=0:d=0', '-ac', '1', '-ar', '22050', '-b:a', '64k', out], check=True)
        os.remove(wav); cache[fname] = text; done += 1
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
