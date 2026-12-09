#!/usr/bin/env python3
"""Import the supplied Nepali lessons 16–35 and What's Next document."""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path

from docx import Document

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "lessons" / "ne"
NE_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
MAJOR = {
    "पछाडि फर्केर हेरौँ (पुनरावलोकन)": "review",
    "माथि हेरौँ (नयाँ शिक्षा)": "teaching",
    "अगाडि हेरौँ (आज्ञापालन)": "practice",
}
BOOKS = (
    "उत्पत्ति", "प्रस्थान", "लेवीहरू", "लेवीयव्यवस्था", "गन्ती", "व्यवस्था", "व्यवस्थाविवरण",
    "यहोशू", "न्यायकर्ताहरू", "न्यायाधीशहरू", "रूथ", "१ शमूएल", "२ शमूएल", "१ राजाहरू", "२ राजाहरू",
    "१ इतिहास", "२ इतिहास", "एज्रा", "नहेम्याह", "एस्तर", "अय्यूब", "भजनसंग्रह", "हितोपदेश", "उपदेशक",
    "श्रेष्ठगीत", "यशैया", "यर्मिया", "विलापगीत", "इजकिएल", "दानिएल", "होशे", "योएल", "आमोस", "ओबदिया",
    "योना", "मिका", "नहूम", "हबकूक", "सपन्याह", "हाग्गै", "जकरिया", "मलाकी", "मत्ती", "मर्कूस", "मरकूस",
    "लूका", "यूहन्ना", "प्रेरित", "रोमी", "१ कोरिन्थी", "२ कोरिन्थी", "गलाती", "एफिसी", "फिलिप्पी", "कलस्सी",
    "१ थेसलोनिकी", "२ थेसलोनिकी", "१ तिमोथी", "२ तिमोथी", "तीतस", "फिलेमोन", "हिब्रू", "याकूब", "१ पत्रुस",
    "२ पत्रुस", "१ यूहन्ना", "२ यूहन्ना", "३ यूहन्ना", "यहूदा", "प्रकाश",
)
BOOK_PATTERN = "|".join(re.escape(book) for book in sorted(BOOKS, key=len, reverse=True))
INLINE_REF = re.compile(rf"({BOOK_PATTERN})\s+[०-९0-9]+:[०-९0-9]+(?:\s*[–—-]\s*(?:[०-९0-9]+:)?[०-९0-9]+)?", re.U)


def lines_from_doc(source: Path) -> list[str]:
    result: list[str] = []
    corrections = {
        "प्रेरित २:१–२४, २:३३, २:३६–४७":
            "प्रेरित २:१–८, २:१२–२४, २:३३, २:३६–४७",
        "आवश्यक परेमा, энэ पुस्तकको पछाडिको “मण्डलीका आधारभूत कुराहरू” खण्डमा प्रभुभोजबारे थप शिक्षा छ।":
            "आवश्यक परेमा, यस पुस्तकको पछाडिको “मण्डलीका आधारभूत कुराहरू” खण्डमा प्रभुभोजबारे थप शिक्षा छ।",
        "केही चिह्न घेराभित्र र बाहिर дुवैतिर देखिन्छन्। बप्तिस्मा एउटा उदाहरण हो: तपाईंको स्थानीय मण्डलीको सदस्यले कसैलाई बप्तिस्मा दिन सक्छ भने, घेराभित्रको चिह्नमा ठीक लगाउनुहोस्। बाहिरको व्यक्तिले मात्र बप्तिस्मा दिन सक्छ भने, घेराबाहिरको चिह्नमा ठीक लगाउनुहोस्।":
            "केही चिह्न घेराभित्र र बाहिर दुवैतिर देखिन्छन्। बप्तिस्मा एउटा उदाहरण हो: तपाईंको स्थानीय मण्डलीको सदस्यले कसैलाई बप्तिस्मा दिन सक्छ भने, घेराभित्रको चिह्नमा ठीक लगाउनुहोस्। बाहिरको व्यक्तिले मात्र बप्तिस्मा दिन सक्छ भने, घेराबाहिरको चिह्नमा ठीक लगाउनुहोस्।",
    }
    for paragraph in Document(source).paragraphs:
        for part in paragraph.text.splitlines():
            text = part.strip()
            if not text:
                continue
            if text.startswith("केही") and "बप्तिस्मा एउटा उदाहरण हो:" in text and re.search(r"[\u0400-\u04ff]", text):
                text = "केही चिह्न घेराभित्र र बाहिर दुवैतिर देखिन्छन्। बप्तिस्मा एउटा उदाहरण हो: तपाईंको स्थानीय मण्डलीको सदस्यले कसैलाई बप्तिस्मा दिन सक्छ भने, घेराभित्रको चिह्नमा ठीक लगाउनुहोस्। बाहिरको व्यक्तिले मात्र बप्तिस्मा दिन सक्छ भने, घेराबाहिरको चिह्नमा ठीक लगाउनुहोस्।"
            elif "энэ पुस्तक" in text:
                text = text.replace("энэ पुस्तक", "यस पुस्तक")
            else:
                text = corrections.get(text, text)
            result.append(text)
    return result


def split_heading(line: str) -> tuple[str, str, str] | None:
    match = re.match(r"पाठ\s*([०-९0-9]+)\s*[—–-]\s*(.+)$", line)
    if not match:
        return None
    number = int(match.group(1).translate(NE_DIGITS))
    title = match.group(2).strip()
    if re.match(r"भाग\s*[२2](?:\s*[:：])", title):
        title = re.sub(r"^भाग\s*[२2]\s*[:：]\s*", "", title)
        return f"lesson-{number}-part-2", f"{number}.2", title
    return f"lesson-{number}", str(number), title


def scripture_reference_line(line: str) -> str | None:
    match = INLINE_REF.match(line)
    if not match:
        return None
    end = len(line)
    # Keep only the reference in catalog summaries, excluding reading prompts and story labels.
    for marker in (" पढ्नुहोस्", " बाट पढ्न", " बाट", " (", " भनेर", " मा भएको"):
        pos = line.find(marker, match.end())
        if pos >= 0:
            end = min(end, pos)
    return line[:end].strip().rstrip("।")


def content_value(line: str):
    # Keep an embedded Bible reference active while leaving the surrounding prose as text.
    match = INLINE_REF.search(line)
    # DOCX reference lists often shorten later citations to just chapter:verse
    # (for example, "प्रेरित २:१–२४, २:३३, २:३६–४७"). Keep each range as
    # its own active link, while retaining punctuation and any following text.
    if match and match.start() == 0:
        tail = line[match.end():]
        short_refs = list(re.finditer(r",\s*([०-९0-9]+:[०-९0-9]+(?:\s*[–—-]\s*(?:[०-९0-9]+:)?[०-९0-9]+)?)", tail))
        if short_refs:
            parts = [{"reference": match.group(0)}]
            cursor = 0
            book = match.group(1)
            for short in short_refs:
                parts.append({"text": tail[cursor:short.start()]})
                parts.append({"reference": f"{book} {short.group(1)}"})
                cursor = short.end()
            parts.append({"text": tail[cursor:]})
            return {"type": "scripture-inline-text", "parts": parts}
    if match and (match.start() > 0 or match.end() < len(line)):
        return {
            "type": "scripture-inline-text",
            "parts": [
                *([{"text": line[:match.start()]}] if match.start() else []),
                {"reference": match.group(0)},
                *([{"text": line[match.end():]}] if match.end() < len(line) else []),
            ],
        }
    # Separate a citation from “read” wording or a parenthetical story title.
    ref = scripture_reference_line(line)
    if ref and ref != line.strip().rstrip("।"):
        return {"type": "scripture-inline", "reference": ref, "suffix": line[len(ref):]}
    return line


def load_base(lesson_id: str) -> dict:
    return json.loads((ROOT / "lessons" / "hi" / f"{lesson_id}.json").read_text(encoding="utf-8"))


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Pass the Nepali 16–35 .docx path.")
    source = Path(sys.argv[1])
    if not source.is_file():
        raise SystemExit(f"Document not found: {source}")
    lines = lines_from_doc(source)
    parsed: list[dict] = []
    active: dict | None = None
    what_next: list[str] = []
    in_next = False
    for line in lines:
        heading = split_heading(line)
        if heading:
            in_next = False
            lesson_id, number, title = heading
            active = {"id": lesson_id, "number": number, "title": title, "sections": []}
            parsed.append(active)
            continue
        if line == "त्यसपछि के गर्ने?":
            active = None
            in_next = True
            what_next = [line]
            continue
        if in_next:
            what_next.append(line)
            continue
        if active is None:
            continue
        if line in MAJOR:
            active["sections"].append({"title": line, "kind": MAJOR[line], "paragraphs": []})
        elif active["id"].endswith("-part-2"):
            active.setdefault("special_lines", []).append(line)
        elif active["sections"]:
            active["sections"][-1]["paragraphs"].append(line)

    standard = {item["id"] for item in parsed if re.fullmatch(r"lesson-(?:1[6-9]|2[0-9]|3[0-5])", item["id"])}
    expected = {f"lesson-{number}" for number in range(16, 36)}
    special_expected = {"lesson-20-part-2", "lesson-23-part-2", "lesson-27-part-2"}
    found = {item["id"] for item in parsed}
    if standard != expected or not special_expected.issubset(found):
        raise SystemExit(f"Lesson headings incomplete. Found: {sorted(found)}")
    if not what_next:
        raise SystemExit("Could not find the What’s Next section.")

    DEST.mkdir(parents=True, exist_ok=True)
    catalog_entries: list[dict] = []
    for item in parsed:
        lesson_id = item["id"]
        base = load_base(lesson_id)
        result = copy.deepcopy(base)
        result["title"] = item["title"]
        result["number"] = item["number"]
        result["duration"] = "२० मिनेट" if lesson_id.startswith("lesson-") and ".2" not in item["number"] else ""
        if ".2" in item["number"]:
            native_number = item["number"].translate(str.maketrans("0123456789", "०१२३४५६७८९"))
            result["eyebrow"] = f"पाठ {native_number}"
        result.pop("videoId", None)
        result["hideVideo"] = True
        result["imageAlt"] = item["title"]
        refs = []
        for section in item.get("sections", []):
            for line in section["paragraphs"]:
                ref = scripture_reference_line(line)
                if ref and ref not in refs:
                    refs.append(ref)
        for line in item.get("special_lines", []):
            ref = scripture_reference_line(line)
            if ref and ref not in refs:
                refs.append(ref)

        if lesson_id == "lesson-20-part-2":
            # Retain the original step-list layout and the separate Scripture reading list.
            source_lines = [line for line in item.get("special_lines", []) if line != "सिकाउनुहोस्"]
            first = source_lines[0]
            steps = [
                {"text": "पवित्रशास्त्रको खण्ड दुईपटक पढ्नुहोस्।"},
                {"text": "यी दुई प्रश्न सोध्नुहोस्:", "subitems": ["यो पवित्रशास्त्रबाट मैले के सिकेँ?", "मैले सिकेको कुरा कसरी पालन गर्नेछु?"]},
                {"text": "पढेको वचनलाई ध्यानमा राखेर प्रार्थना गर्नुहोस्।"},
                {"text": "आफूलाई थाहा भएको कुनै पाप छ भने त्यसलाई स्वीकार गर्नुहोस्।"},
                {"text": "एउटा सत्य दिनभरि सम्झिरहनुहोस्।"},
            ]
            parsed_steps = {"type": "steps", "items": steps}
            plan_index = next((i for i, line in enumerate(source_lines) if line == "योजना बनाउनुहोस्"), None)
            if plan_index is None:
                raise SystemExit("Lesson 20.2 is missing its plan section.")
            reading = [line.replace("☐", "").strip() for line in source_lines[plan_index + 1:] if line.startswith("☐")]
            intro = source_lines[plan_index + 1:plan_index + 2]
            result["sections"] = [
                {"title": "ख्रीष्टमा रहने पाँच कदम", "kind": "teaching", "paragraphs": [content_value(first), parsed_steps]},
                {"title": "योजना बनाउनुहोस्", "kind": "practice", "paragraphs": [content_value(x) for x in intro]},
                {"title": "पढ्नुपर्ने खण्डहरू", "kind": "practice", "paragraphs": [content_value(x) for x in reading]},
            ]
            refs.extend(reading[:1])
            refs = ["मत्ती ५:१–७:२९"]
        elif lesson_id == "lesson-23-part-2":
            paragraphs = [content_value(line) for line in item.get("special_lines", []) if line != "सिकाउनुहोस्"]
            # The testimony illustration is text-neutral and was part of the existing layout.
            illustration = next((p for p in base["sections"][0]["paragraphs"] if isinstance(p, dict) and p.get("type") == "image"), None)
            if illustration:
                illustration = {**illustration, "alt": "गवाही सुनाउने तीन भाग र प्रश्नको चित्र"}
                insert_at = next((i + 1 for i, p in enumerate(paragraphs) if isinstance(p, str) and p.startswith("आफ्नो गवाही छोटो")), len(paragraphs))
                paragraphs.insert(insert_at, illustration)
            result["sections"] = [{"title": "गवाही र येशूको कथा साझा गर्नुहोस्", "kind": "teaching", "paragraphs": paragraphs}]
        elif lesson_id == "lesson-27-part-2":
            paragraphs = [content_value(line) for line in item.get("special_lines", [])]
            result["sections"] = [{"title": "स्वस्थ मण्डलीको नक्सा", "kind": "teaching", "paragraphs": paragraphs}]
            result["images"] = [
                {**image, "alt": "मण्डलीको विवरण र स्वास्थ्य जाँच फाराम"}
                if "hindi-healthy-church-tracking.png" in image.get("src", "") else image
                for image in result.get("images", [])
            ]
            if result.get("images"):
                result["image"] = result["images"][0]["src"]
        else:
            if len(base.get("sections", [])) != len(item["sections"]):
                raise SystemExit(f"Section count mismatch for {lesson_id}.")
            for target, translated in zip(result["sections"], item["sections"]):
                target["title"] = translated["title"]
                target["paragraphs"] = [content_value(line) for line in translated["paragraphs"]]

        if lesson_id == "lesson-23-part-2":
            refs = ["गवाही र येशूको कथा"]
        elif lesson_id == "lesson-27-part-2":
            refs = ["स्वस्थ मण्डलीको नक्सा"]
        result["ref"] = "; ".join(refs[:4]) or result.get("ref", "")
        (DEST / f"{lesson_id}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        catalog_entries.append({"id": lesson_id, "number": item["number"], "title": item["title"], "ref": result["ref"], "duration": result["duration"]})

    # Align the translated What’s Next content with the existing seven-section page.
    base_next = load_base("what-next")
    source_sections: list[dict] = []
    title = ""
    for line in what_next[1:]:
        if line in {"बाइबल पढ्ने योजना", "१–३–९ चेला बनाउने समूह", "स्वस्थ मण्डलीको नक्सा", "आधारभूत तालिम", "तरवारका प्रश्नहरू", "सही सिद्धान्त"}:
            title = line
            source_sections.append({"title": line, "paragraphs": []})
        elif source_sections:
            source_sections[-1]["paragraphs"].append(line)
        else:
            source_sections.append({"title": "", "paragraphs": [line]})
    if len(source_sections) != len(base_next["sections"]):
        raise SystemExit(f"What’s Next section count mismatch: {len(source_sections)}")
    next_result = copy.deepcopy(base_next)
    next_result["title"] = "त्यसपछि के गर्ने?"
    next_result["hideVideo"] = True
    next_result["hidePicture"] = True
    for i, (target, translated) in enumerate(zip(next_result["sections"], source_sections)):
        target["title"] = translated["title"]
        target["paragraphs"] = [content_value(line) for line in translated["paragraphs"]]
        if i == 2:
            image = next((p for p in base_next["sections"][i]["paragraphs"] if isinstance(p, dict) and p.get("type") == "image"), None)
            if image:
                target["paragraphs"].append({**image, "alt": "तीन जना नयाँ अगुवाबाट थप अगुवाहरू तयार पार्ने चित्र"})
        if i == 5:
            # The existing diagram contains Hindi text, so retain the translated questions as text only.
            target["paragraphs"] = [p for p in target["paragraphs"] if not isinstance(p, dict) or p.get("type") != "image"]
    (DEST / "what-next.json").write_text(json.dumps(next_result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    catalog_entries.append({"id": "what-next", "number": "Next", "title": next_result["title"], "ref": "अर्को चरण", "duration": ""})

    catalog_path = ROOT / "catalog-ne.js"
    catalog_text = catalog_path.read_text(encoding="utf-8")
    block = re.search(r"const lessons = \[(.*?)\n  \];", catalog_text, re.S)
    if not block:
        raise SystemExit("Could not locate Nepali lesson catalog array.")
    existing = re.findall(r"^\s*\{id:'([^']+)'.*?\},?$", block.group(1), re.M)
    retained = [line.rstrip().rstrip(",") + "," for line in block.group(1).splitlines() if (match := re.match(r"\s*\{id:'([^']+)'", line)) and match.group(1) not in {x["id"] for x in catalog_entries}]
    rendered = []
    for entry in catalog_entries:
        fields = ", ".join(f"{key}:{json.dumps(value, ensure_ascii=False)}" for key, value in entry.items())
        rendered.append(f"    {{{fields}}},")
    # Preserve lesson 1–15 and the introduction exactly as already imported.
    content = "\n" + "\n".join(retained + rendered)
    catalog_text = catalog_text[:block.start(1)] + content + catalog_text[block.end(1):]
    catalog_path.write_text(catalog_text, encoding="utf-8")

    odd = [(i, line) for i, line in enumerate(lines, 1) if re.search(r"[\u0400-\u04FF]", line)]
    print(f"Imported {len(catalog_entries) - 1} lessons and What’s Next; preserved intro and lessons 1–15.")
    if odd:
        print("Review possible Cyrillic characters in source text:")
        for i, line in odd:
            print(f"{i}: {line}")


if __name__ == "__main__":
    main()
