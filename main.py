"""Lock the Character, Lock the Look - make.fun entry.

Writes a dense, reusable AI-video formula to /output/entry.txt:
one original character (Milo) locked by identity anchors, a
reference sheet, a shot-prompt template, continuity rules, a
fixed voice, and QC/export defaults, inside 1,000 characters.
Every rule is a default another creator can run as written.
"""

import os


def build_text() -> str:
    """Assemble the formula section by section.

    Anchors first (the words repeated verbatim in every shot),
    then reference, shot template, continuity, sound, QC, and
    the troubleshooting fixes for when a shot drifts.
    """
    lock = (
        "LOCK: Milo (original), 8, round face, copper side-part, "
        "freckles, teal hoodie, mustard scarf, navy shorts, 3.5-head "
        "body. Palette/outfit/hair never change."
    )
    ref = (
        "1 REF: front/side/back/3-4 + smile/frown/surprise sheet; "
        "pass refs every shot (LoRA/adapter if supported, else "
        "image-ref + seed 4217)."
    )
    shot = (
        "2 SHOT: '[anchors verbatim] + [action], [place], 35mm "
        "eye-level slow push-in, soft window light, clay-render 3D. "
        "Negative: new face/hair/outfit, extra fingers, text, "
        "watermark, morphing.'"
    )
    continuity = (
        "3 CONTINUITY: same seed/refs/wardrobe/props; shot log "
        "(place, prop, eyeline, screen direction); last frame = "
        "next first frame; cut on action."
    )
    sound = (
        "4 SOUND: fixed voice (bright boy, slight lisp, one TTS "
        "voice+rate); dialogue first, animate/lip-sync to it; room "
        "tone, piano -18dB under voice, SFX on action."
    )
    qc = (
        "5 QC: reject drift/flicker/warped hands; zoom-check face "
        "vs ref; deflicker, 24fps, upscale 1080x1920 H.264, -14 LUFS."
    )
    fix = (
        "FIX: drift=raise ref weight, lower motion; flicker=lock "
        "seed; bad lips=shorten/re-time line."
    )
    return "\n".join([lock, ref, shot, continuity, sound, qc, fix])


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = build_text()
    assert 1 <= len(text) <= 1000, "formula must fit the 1000 character gate"
    assert text.strip(), "formula must not be blank"
    assert "  " not in text, "economy of words: no double spaces"
    for marker in ("LOCK:", "1 REF:", "2 SHOT:", "3 CONTINUITY:",
                   "4 SOUND:", "5 QC:", "FIX:"):
        assert marker in text, f"missing section {marker}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
