"""여러 장면 영상을 9:16 1080×1920 쇼츠 한 편으로 이어 붙인다 — 자막·오른쪽 위 '광고' 표기를 입힌다.

    python docs/beauty-shorts/build_clip.py <설정.json> --fonts <bhs.ttf·noto700.ttf가 있는 폴더>

설정 예 (videos/L_3ce_tint.json):
{
  "out": "L_3ce_tint_shorts.mp4",
  "clips": [
    {"src": "L_3ce_hand_swatch.mp4", "subs": [[0, 2.5, "1차, 손등 발색"], [2.5, 5, "톡톡, 블러 느낌"]]},
    {"src": "L_3ce_tint_apply_5s.mp4", "subs": [[0, 2.2, "2차, 입술에 콕"]]}
  ]
}
설정 파일이 있는 폴더 기준으로 src·out 경로를 찾는다. 없는 src는 건너뛰고 알려준다.
"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

W, H = 1080, 1920


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def render(src, subs, out, fonts):
    bhs, noto = fonts / "bhs.ttf", fonts / "noto700.ttf"
    f = [f"scale={W}:{H}:force_original_aspect_ratio=increase", f"crop={W}:{H}", "fps=30", "setsar=1"]
    # 광고 표기: 오른쪽 맨 위 구석, 알아볼 수 있는 가장 작은 크기 (studio.html 장면 이미지와 같은 위치·크기)
    f.append(f"drawbox=x={W - 94}:y=22:w=70:h=38:color=black@0.45:t=fill")
    f.append(f"drawtext=fontfile='{noto}':text='광고':fontsize=26:fontcolor=white:x={W - 82}:y=29")
    for a, b, text in subs:
        f.append(f"drawtext=fontfile='{bhs}':text='{esc(text)}':fontsize=92:fontcolor=white:borderw=18:bordercolor=0x111111"
                 f":x=(w-text_w)/2:y={int(H * 0.8) - 150}:enable='between(t,{a},{b})'")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", ",".join(f), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--fonts", required=True)
    a = ap.parse_args()
    cfg_path = Path(a.config).resolve()
    cfg, base, fonts = json.loads(cfg_path.read_text(encoding="utf-8")), cfg_path.parent, Path(a.fonts).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, c in enumerate(cfg["clips"]):
            src = base / c["src"]
            if not src.exists():
                print(f"건너뜀(파일 없음): {c['src']}")
                continue
            part = Path(tmp) / f"part{i}.mp4"
            render(src, c.get("subs", []), part, fonts)
            parts.append(part)
        if not parts:
            raise SystemExit("이어 붙일 영상이 없습니다")
        lst = Path(tmp) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        out = base / cfg["out"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                        "-movflags", "+faststart", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    main()
