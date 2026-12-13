import os

TEXT = """Weekend Coco-Inspired Perfume (10 ml, original dupe)
You need: 10 ml spray bottle, dropper, 7 ml perfumer's alcohol (or plain vodka), 1 ml distilled water, essential/fragrance oils below.
1. Base in bottle: 6 drops patchouli, 3 vetiver, 4 vanilla, 6 white musk.
2. Heart: 5 May rose, 4 jasmine, 3 lychee fragrance oil. Lychee is my bridge: it keeps the rose bright and juicy, never powdery.
3. Top: 8 Sicilian orange, 6 bergamot. That citrus sparkle over a warm, musky base is the signature contrast.
4. Add alcohol, shake 30 seconds, add water, shake again. Rest 48 hours in a dark cupboard, shaking daily; wearable now, rounder by day 3.
Use 1-2 sprays on pulse points. Patch-test first; keep from flame/eyes; stop if irritated. Too sharp? +2 musk. Too sweet? +2 bergamot.
"""

def validate(text):
    """Entry gate: UTF-8 text of 1-800 characters, non-blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not text.strip():
        raise ValueError("entry must not be blank")
    count = len(text)
    if not 1 <= count <= 800:
        raise ValueError(f"entry must be 1-800 chars, got {count}")
    text.encode("utf-8")  # must round-trip as UTF-8
    return count


count = validate(TEXT)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
print(count)
