import os, time, json, sys
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

T = os.path.dirname(os.path.abspath(__file__))
MODEL = "Qwen/Qwen3-TTS-12Hz-0.6B-Base"
ref_audio = os.path.join(T, "ref-segment-prompt-cut.wav")
ref_text = ("His real name. Oda named him after the swirl on top of ramen \u2014 narutomaki. "
            "Look at his eyebrows. That's the swirl. Then Kishimoto started Naruto in the same magazine. "
            "Oda took one look and knew it was running for years.")
lines = [
    ("line1", "Everyone's got Blackbeard wrong. He's already holding a third Devil Fruit."),
    ("line2", "Oda named him after the swirl on top of ramen \u2014 narutomaki."),
]
ts = time.strftime("%Y%m%d-%H%M%S")
results = {"model": MODEL, "timestamp": ts, "lines": []}
t0 = time.time()
tts = Qwen3TTSModel.from_pretrained(MODEL, device_map="cpu", dtype=torch.float32)
results["model_load_s"] = round(time.time() - t0, 2)
print("LOAD_S", results["model_load_s"], flush=True)
for name, text in lines:
    t1 = time.time()
    wavs, sr = tts.generate_voice_clone(text=text, language="English", ref_audio=ref_audio, ref_text=ref_text)
    gen_s = time.time() - t1
    out = os.path.join(T, f"qwen3-tts-test-{name}-{ts}.wav")
    sf.write(out, wavs[0], sr)
    dur = len(wavs[0]) / sr
    words = len(text.split())
    results["lines"].append({"name": name, "text": text, "file": out, "gen_s": round(gen_s, 2),
                             "duration_s": round(dur, 3), "words": words,
                             "wpm": round(words / dur * 60, 1), "sr": sr})
    print(name, results["lines"][-1], flush=True)
with open(os.path.join(T, f"trial-results-{ts}.json"), "w") as f:
    json.dump(results, f, indent=2)
print("TRIAL_DONE", flush=True)
