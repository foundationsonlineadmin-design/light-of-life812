#!/usr/bin/env python3
"""Import the user-supplied Nepali lesson document into the app's JSON schema."""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

from docx import Document


ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else None
DEST = ROOT / "lessons" / "ne"
NE_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
EN_DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
SECTION_KINDS = {
    "पछाडि फर्केर हेरौँ (पुनरावलोकन)": "review",
    "माथि हेरौँ (नयाँ शिक्षा)": "teaching",
    "अगाडि हेरौँ (आज्ञापालन)": "practice",
}
BOOK_NAMES = {
    "निर्गमन": "प्रस्थान", "यहोशू": "यहोशू", "न्यायियों": "न्यायकर्ताहरू",
    "1 शमूएल": "१ शमूएल", "2 शमूएल": "२ शमूएल", "यशायाह": "यशैया",
    "यिर्मयाह": "यर्मिया", "मरकुस": "मर्कूस", "प्रेरितों के काम": "प्रेरित",
    "रोमियों": "रोमी", "1 कुरिन्थियों": "१ कोरिन्थी", "2 कुरिन्थियों": "२ कोरिन्थी",
    "फिलिप्पियों": "फिलिप्पी", "1 थिस्सलुनीकियों": "१ थेसलोनिकी",
    "2 थिस्सलुनीकियों": "२ थेसलोनिकी", "1 तीमुथियुस": "१ तिमोथी",
    "2 तीमुथियुस": "२ तिमोथी", "तीतुस": "तीतस", "इब्रानियों": "हिब्रू",
    "1 पतरस": "१ पत्रुस", "2 पतरस": "२ पत्रुस", "1 यूहन्ना": "१ यूहन्ना",
    "2 यूहन्ना": "२ यूहन्ना", "3 यूहन्ना": "३ यूहन्ना", "प्रकाशितवाक्य": "प्रकाश",
}


def normalized_digits(text: str) -> str:
    return text.translate(NE_DIGITS)


def lesson_ref(text: str) -> str:
    text = text.translate(EN_DIGITS)
    for old, new in sorted(BOOK_NAMES.items(), key=lambda pair: -len(pair[0])):
        text = re.sub(rf"(?<!\S){re.escape(old)}(?=\s|$)", new, text)
    return text


def run() -> None:
    if SOURCE is None or not SOURCE.is_file():
        raise SystemExit("Pass the translated Nepali .docx path as the first argument.")

    paragraphs = [p.text.strip() for p in Document(SOURCE).paragraphs if p.text.strip()]
    story_title = paragraphs[0]
    themes: list[str] = []
    gospel: list[str] = []
    lesson_blocks: dict[int, dict] = {}
    current_lesson: dict | None = None
    current_section: dict | None = None

    for line in paragraphs[1:]:
        match = re.match(r"पाठ\s*([०-९0-9]+)\s*[—–-]\s*(.+)$", line)
        if match:
            number = int(normalized_digits(match.group(1)))
            current_lesson = {"title": match.group(2).strip(), "sections": []}
            lesson_blocks[number] = current_lesson
            current_section = None
            continue

        if current_lesson is None:
            if line in {"सृष्टि", "पाप", "येशू ख्रीष्ट", "विश्वास"}:
                themes.append(line)
            elif re.match(r"^(?:[१-९]|१०|११|१२)\s*[—–-]", line):
                gospel.append(line)
            continue

        if line in SECTION_KINDS:
            current_section = {"title": line, "kind": SECTION_KINDS[line], "paragraphs": []}
            current_lesson["sections"].append(current_section)
        elif current_section is not None:
            current_section["paragraphs"].extend(part.strip() for part in line.splitlines() if part.strip())

    expected = set(range(1, 16))
    if set(lesson_blocks) != expected:
        raise SystemExit(f"Expected lessons 1–15; found {sorted(lesson_blocks)}.")
    if len(themes) != 4 or len(gospel) != 12:
        raise SystemExit(f"Jesus Story extraction incomplete: {len(themes)} themes, {len(gospel)} statements.")

    DEST.mkdir(parents=True, exist_ok=True)
    hi_story = json.loads((ROOT / "lessons/hi/jesus-story.json").read_text(encoding="utf-8"))
    story = copy.deepcopy(hi_story)
    story["title"] = story_title.split("—", 1)[0].strip()
    story["ref"] = "हातको सुसमाचार"
    story["duration"] = "१५ मिनेट"
    story.pop("videoId", None)
    story["hideVideo"] = True
    story["outline"] = themes
    story["handGospel"] = gospel
    story_section = story["sections"][0]
    story_section["title"] = story_title
    theme_iter = iter(themes[1:])
    gospel_iter = iter(gospel)
    rewritten = []
    for item in story_section["paragraphs"]:
        if isinstance(item, dict) and item.get("type") == "theme":
            rewritten.append({**item, "text": next(theme_iter)})
        elif isinstance(item, dict) and item.get("type") == "image":
            step = int(re.search(r"चरण\s*(\d+)", item.get("alt", "")).group(1))
            rewritten.append({**item, "alt": f"हातको सुसमाचार, चरण {str(step).translate(EN_DIGITS)} को चित्र"})
        elif isinstance(item, str):
            rewritten.append(next(gospel_iter))
        else:
            rewritten.append(item)
    story_section["paragraphs"] = rewritten
    (DEST / "jesus-story.json").write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for number, translated in lesson_blocks.items():
        lesson_id = f"lesson-{number}"
        base = json.loads((ROOT / "lessons/hi" / f"{lesson_id}.json").read_text(encoding="utf-8"))
        if len(base.get("sections", [])) != len(translated["sections"]):
            raise SystemExit(f"Section count mismatch for {lesson_id}.")
        result = copy.deepcopy(base)
        result["title"] = translated["title"]
        result["ref"] = lesson_ref(base.get("ref", ""))
        result["duration"] = "२० मिनेट"
        result.pop("videoId", None)
        result["hideVideo"] = True
        result["imageAlt"] = translated["title"]
        for target, source in zip(result["sections"], translated["sections"]):
            target["title"] = source["title"]
            target["paragraphs"] = source["paragraphs"]
        (DEST / f"{lesson_id}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Imported {len(lesson_blocks)} lessons and Jesus Story into {DEST}")


if __name__ == "__main__":
    run()
