#!/usr/bin/env python3
"""IndexTTS2 (OFFICIAL PyTorch build) clone test — runs on a GitHub Actions runner.

Ref = prompt-v2.wav, the exact prompt cut the production Qwen v2 pipeline uses
(13.09s @ 24kHz, cut from courtney-clone-reference-v2.wav). Raw model output,
no post-processing.

Delivery uses the model's documented emotion vector
(order confirmed from indextts/infer_v2.py source:
 [happy, angry, sad, afraid, disgusted, melancholic, surprised, calm]).
Run #2 ran HOT (angry 0.80, alpha 1.0) and Courtney called it "way too
extreme", so run #3 pulls the vector right back to ~a quarter of run #2's
intensity with emo_alpha halved: a mild angry lean with small happy +
surprised lift — natural, present delivery, heat without performance.
infer() auto-caps the biased sum at 0.8 (normalize_emo_vec).
emo_alpha=0.5, use_random=False, fixed seeds for reproducibility.
Writes status.json as it goes and gen-meta.json at the end.
"""
import os, sys, json, time, random, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "prompt-v2.wav")
CKPT = os.path.join(HERE, "checkpoints")
EMO_VECTOR = [0.10, 0.25, 0.0, 0.0, 0.0, 0.0, 0.05, 0.0]  # happy, angry, sad, afraid, disgusted, melancholic, surprised, calm
EMO_ALPHA = 0.5


def status(**kw):
    kw.setdefault("ts", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    json.dump(kw, open(os.path.join(HERE, "status.json"), "w"), indent=1)


def main():
    import torch
    torch.manual_seed(1234)
    random.seed(1234)
    lines = json.load(open(os.path.join(HERE, "lines.json")))
    status(state="loading_model", emo_vector=EMO_VECTOR, emo_alpha=EMO_ALPHA)

    from indextts.infer_v2 import IndexTTS2
    t0 = time.time()
    tts = IndexTTS2(
        cfg_path=os.path.join(CKPT, "config.yaml"),
        model_dir=CKPT,
        use_fp16=False,
        device="cpu",
        use_cuda_kernel=False,
        use_deepspeed=False,
        use_qwen_emo=False,  # emotion comes from emo_vector, not emo_text
    )
    load_s = round(time.time() - t0, 1)
    print(f"MODEL_LOAD {load_s}s", flush=True)
    status(state="generating", model_load_s=load_s, done=0)

    import soundfile as sf
    meta = []
    for i, text in enumerate(lines):
        out = os.path.join(HERE, f"line-{i+1}.wav")
        t1 = time.time()
        tts.infer(
            spk_audio_prompt=REF,
            text=text,
            output_path=out,
            emo_vector=EMO_VECTOR,
            emo_alpha=EMO_ALPHA,
            use_emo_text=False,
            use_random=False,
            verbose=True,
        )
        gen_s = round(time.time() - t1, 1)
        if not os.path.exists(out) or os.path.getsize(out) < 10000:
            raise RuntimeError(f"line {i+1}: output missing or trivially small: {out}")
        info = sf.info(out)
        dur = round(info.frames / info.samplerate, 2)
        words = len(text.replace("\u2014", " ").split())
        m = {"i": i + 1, "text": text, "path": out, "gen_s": gen_s,
             "dur_s": dur, "sr": info.samplerate,
             "wpm": round(words / dur * 60, 1),
             "bytes": os.path.getsize(out)}
        meta.append(m)
        print(f"line {i+1}: gen={gen_s}s dur={dur}s wpm={m['wpm']} :: {text}", flush=True)
        status(state="generating", model_load_s=load_s, done=i + 1, meta=meta)

    json.dump({"model": "IndexTTS2 (official, CPU fp32)", "model_load_s": load_s,
              "emo_vector": EMO_VECTOR, "emo_alpha": EMO_ALPHA, "lines": meta},
              open(os.path.join(HERE, "gen-meta.json"), "w"), indent=1)
    status(state="done", model_load_s=load_s, meta=meta)
    print("INDEXTTS2_GHA_DONE", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        status(state="error", error=traceback.format_exc())
        raise
