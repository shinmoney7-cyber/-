"""Build mobile.html from mobile.src.html.

Copies the script data and drawing code from studio.html (so both apps draw
scenes the same way) and embeds the fixed model's reference photos as data
URIs, placed per scene as listed in photos/README.md.

    python docs/beauty-shorts/build_mobile.py
"""
import base64
import json
from pathlib import Path

HERE = Path(__file__).parent
REF = HERE / "photos" / "reference"

# model photos the app offers (phase: 메이크업 전/후); 가디건 세트 = 현재 뷰티 모델, 맨 앞
MODELS = [
    ("cardigan_bare_loose", "ref_cardigan_bare_loose.webp", "전", "풀어 내린 머리", "하늘색 가디건 · 미소"),
    ("cardigan_bare_tied", "ref_cardigan_bare_tied.webp", "전", "묶은 머리", "라벤더 가디건 · 정면"),
    ("cardigan_bare_lavender", "ref_cardigan_bare_lavender.webp", "전", "풀어 내린 머리", "라벤더 가디건 · 정면"),
    ("cardigan_makeup_smile", "ref_cardigan_makeup_smile.webp", "후", "풀어 내린 머리", "하늘색 가디건 · 웃음"),
    ("cardigan_makeup_tied", "ref_cardigan_makeup_tied.webp", "후", "묶은 머리", "라벤더 가디건 · 미소"),
    ("cardigan_makeup_blonde", "ref_cardigan_makeup_blonde.webp", "후", "풀어 내린 머리", "금발 · 하늘색 가디건 · 웃음"),
    # 2026-11 추가 사진 (사용자 제공) — 고정 뷰티 모델과 얼굴·머리색이 달라 장면 기본값에는 쓰지 않는다
    ("add_darkhair_bluknit_bare", "ref_add_darkhair_bluknit_bare.webp", "전", "묶은 머리", "흑갈색 머리 · 하늘색 니트 · 생얼 (아래 메이크업 사진과 전후 짝)"),
    ("add_darkhair_bluknit_smile", "ref_add_darkhair_bluknit_smile.webp", "후", "묶은 머리", "흑갈색 머리 · 하늘색 니트 · 활짝 웃음"),
    ("add_pink_blouse_smile", "ref_add_pink_blouse_smile.webp", "전", "반묶음 머리", "적갈색 긴 머리 · 핑크 블라우스 · 내추럴 미소"),
    ("add_closeup_chin_bare", "ref_add_closeup_chin_bare.webp", "전", "묶은 머리", "흑발 · 턱 괴고 클로즈업 · 생얼 (아래 메이크업과 전후 짝)"),
    ("add_closeup_chin_makeup", "ref_add_closeup_chin_makeup.webp", "후", "묶은 머리", "흑발 · 턱 괴고 클로즈업 · 메이크업"),
    ("add_bangs_liner_bare", "ref_add_bangs_liner_bare.webp", "전", "앞머리", "흑발 앞머리 · 아이라이너 펜슬 들고 · 생얼 (아래 메이크업과 전후 짝)"),
    ("add_bangs_liner_makeup", "ref_add_bangs_liner_makeup.webp", "후", "앞머리", "흑발 앞머리 · 아이라이너 펜슬 들고 · 메이크업"),
    ("add_darkhair_wedding_smile", "ref_add_darkhair_wedding_smile.webp", "후", "풀어 내린 머리", "흑갈색 머리 · 웨딩 분위기(꽃벽·면사포) · 웃음"),
    ("add_darkhair_bluknit_tint_apply", "ref_add_darkhair_bluknit_tint_apply.webp", "후", "묶은 머리", "3CE 틴트를 입술에 바르는 장면 (L안 사용 장면)"),
    ("add_bubblegum", "ref_add_bubblegum.webp", "후", "풀어 내린 머리", "브라운 머리 · 하늘색 니트 · 풍선껌(귀여움)"),
    ("add_bob_whitetee", "ref_add_bob_whitetee.webp", "후", "풀어 내린 머리", "브라운 단발 · 흰 티셔츠 · 미소"),
    ("add_full_lavender_skirt", "ref_add_full_lavender_skirt.webp", "후", "풀어 내린 머리", "전신 · 라벤더 카라 니트 · 흰 스커트"),
    ("add_full_white_jeans", "ref_add_full_white_jeans.webp", "후", "묶은 머리", "전신 · 흰 니트 · 청바지"),
    ("bare_loose", "ref_bare_loose.webp", "전", "풀어 내린 머리", "블라우스 · 정면"),
    ("bare", "ref_bare.webp", "전", "풀어 내린 머리", "블라우스 · 미소"),
    ("bare_tshirt_tied", "ref_bare_tshirt_tied.webp", "전", "묶은 머리", "티셔츠 · 볼에 손"),
    ("makeup_1", "ref_makeup_1.webp", "후", "풀어 내린 머리", "블라우스 · 정면"),
    ("makeup_2", "ref_makeup_2.webp", "후", "풀어 내린 머리", "블라우스 · 웨이브"),
    ("makeup_smile", "ref_makeup_smile.webp", "후", "풀어 내린 머리", "블라우스 · 웃음"),
    ("makeup_smile_tied", "ref_makeup_smile_tied.webp", "후", "묶은 머리", "블라우스 · 웃음"),
]

# default photo per scene key ("A-0" = A안 1번); the user can change it in the app.
# D~F안(오픈·도포): 스킨케어 도포·윤기 장면은 생얼만, 메이크업 사진은 쿠션을 올린 뒤(F11~)부터
SCENE_PHOTOS = {
    "A-0": "ref_cardigan_bare_loose.webp",
    "A-3": "ref_cardigan_bare_tied.webp",
    "A-4": "ref_cardigan_makeup_smile.webp",
    "A-5": "ref_cardigan_makeup_tied.webp",
    "B-3": "ref_cardigan_bare_loose.webp",
    "B-4": "ref_cardigan_makeup_smile.webp",
    "C-0": "ref_bare_loose.webp",
    "C-2": "ref_bare.webp",
    "C-3": "ref_cardigan_makeup_tied.webp",
    "D-3": "ref_cardigan_bare_tied.webp",
    "D-4": "ref_cardigan_bare_loose.webp",
    "D-5": "ref_cardigan_bare_loose.webp",
    "E-4": "ref_cardigan_bare_tied.webp",
    "E-5": "ref_cardigan_bare_tied.webp",
    "E-6": "ref_cardigan_bare_tied.webp",
    "E-7": "ref_cardigan_bare_loose.webp",
    "E-8": "ref_cardigan_bare_loose.webp",
    "F-5": "ref_cardigan_bare_tied.webp",
    "F-6": "ref_cardigan_bare_tied.webp",
    "F-7": "ref_cardigan_bare_tied.webp",
    "F-8": "ref_cardigan_bare_tied.webp",
    "F-9": "ref_cardigan_bare_loose.webp",
    "F-10": "ref_cardigan_makeup_smile.webp",
    "F-11": "ref_cardigan_makeup_tied.webp",
    "F-12": "ref_cardigan_makeup_smile.webp",
    "H-0": "ref_cardigan_bare_loose.webp",
    "H-4": "ref_cardigan_bare_loose.webp",
    "H-5": "ref_cardigan_bare_tied.webp",
    "H-6": "ref_cardigan_bare_tied.webp",
    "H-7": "ref_cardigan_bare_tied.webp",
    "H-8": "ref_cardigan_bare_loose.webp",
    "H-9": "ref_cardigan_bare_loose.webp",
    "L-0": "ref_add_darkhair_bluknit_smile.webp",
    "L-4": "ref_add_darkhair_bluknit_smile.webp",
    "L-5": "ref_add_darkhair_bluknit_tint_apply.webp",
    "L-8": "ref_add_darkhair_bluknit_smile.webp",
    "L-9": "ref_add_darkhair_bluknit_smile.webp",
    "I-0": "ref_add_bangs_liner_makeup.webp",
    "I-1": "ref_add_bangs_liner_bare.webp",
    "I-6": "ref_add_bangs_liner_bare.webp",
    "I-11": "ref_add_bangs_liner_makeup.webp",
    "I-12": "ref_add_bangs_liner_makeup.webp",
    "I-13": "ref_add_bangs_liner_makeup.webp",
    "I-14": "ref_add_bangs_liner_makeup.webp",
    "I-15": "ref_add_bangs_liner_makeup.webp",
    "I-17": "ref_add_bangs_liner_makeup.webp",
    "I-18": "ref_add_bangs_liner_makeup.webp",
}


def between(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def main():
    studio = (HERE / "studio.html").read_text(encoding="utf-8")
    data = between(studio, "const VERSIONS = {", "let state = ")
    data += "const risky = text => RISKY.filter(w => text.includes(w));\n"
    draw = between(studio, "/* ---------- drawing ---------- */", "/* ---------- UI ---------- */")

    by_file = {f: mid for mid, f, *_ in MODELS}
    models = json.dumps([
        {"id": mid, "phase": phase, "hair": hair, "look": look,
         "src": "data:image/webp;base64," + base64.b64encode((REF / f).read_bytes()).decode()}
        for mid, f, phase, hair, look in MODELS
    ], ensure_ascii=False)
    scenes = json.dumps({k: by_file[v] for k, v in SCENE_PHOTOS.items()})
    # 버전별 기본 얼굴: 그 버전 장면 사진 중 가장 많이 쓴 모델, 없으면 전체에서 가장 많이 쓴 모델
    from collections import Counter
    allc = Counter(SCENE_PHOTOS.values())
    faces = {"_": by_file[allc.most_common(1)[0][0]]}
    for v in sorted({k.split("-")[0] for k in SCENE_PHOTOS}):
        c = Counter(f for k, f in SCENE_PHOTOS.items() if k.split("-")[0] == v)
        faces[v] = by_file[c.most_common(1)[0][0]]
    faces = json.dumps(faces)

    src = (HERE / "mobile.src.html").read_text(encoding="utf-8")
    out = src.replace("/*@DATA@*/", data).replace("/*@MODELS@*/", models).replace("/*@SCENES@*/", scenes).replace("/*@DRAW@*/", draw).replace("/*@FACES@*/", faces)
    (HERE / "mobile.html").write_text(out, encoding="utf-8")
    print(f"mobile.html: {len(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
