import subprocess
import numpy as np

def load_audio(path):
    out = subprocess.run(
        ["ffmpeg", "-nostdin", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(out, np.float32)

AUDIO = "FISC_PwC_20261028.m4a"      # 音声ファイルのパス
audio = load_audio(AUDIO)

import sys
import time
from faster_whisper import WhisperModel


MODEL_DIR = "/Users/kazu/github/faster-whisper-medium"  # ダウンロードしたモデルのフォルダ
OUT_TXT = "FISC_PwC_20261028.txt"
OUT_SRT = "FISC_PwC_20261028.srt"

# GPU(NVIDIA)があれば device="cuda", compute_type="float16" に変更
model = WhisperModel(MODEL_DIR, device="cpu", compute_type="int8")

start = time.time()
segments, info = model.transcribe(
    audio,
    language="ja",
    beam_size=5,
    vad_filter=True,  # 無音区間をスキップ
)
print(f"言語: {info.language}, 音声長: {info.duration/60:.1f}分", flush=True)


def fmt_ts(sec, sep=","):
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    ms = int((s - int(s)) * 1000)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{ms:03d}"


with open(OUT_TXT, "w", encoding="utf-8") as ftxt, \
     open(OUT_SRT, "w", encoding="utf-8") as fsrt:
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        ftxt.write(f"[{fmt_ts(seg.start, '.')[:8]}] {text}\n")
        fsrt.write(f"{i}\n{fmt_ts(seg.start)} --> {fmt_ts(seg.end)}\n{text}\n\n")
        fsrt.flush()
        ftxt.flush()
        print(f"[{fmt_ts(seg.start, '.')[:8]}] {text}", flush=True)
        # 進捗表示（経過時間）
        if i % 50 == 0:
            print(f"--- 経過 {int(time.time()-start)}秒 ---", file=sys.stderr, flush=True)

print(f"完了: {OUT_TXT} / {OUT_SRT} （{int(time.time()-start)}秒）")



