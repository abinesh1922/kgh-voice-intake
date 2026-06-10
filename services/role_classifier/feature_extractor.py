from collections import defaultdict  # defaultdict provide a default value for keys (default for string is empty string)
# import json

# with open("../../sarvam_output/new-audio.wav.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# entries = data["diarized_transcript"]["entries"]

STRONG_DOCTOR_HINTS = [
    "என்ன பிரச்சனை",
    "உங்களுக்கு",
    "எந்த",
    "எப்போ",
    "இருக்கா",
    "எடுத்தீங்க",
    "பார்த்தீங்க",
    "feel ஆகுதா",
    "வேறு ஏதாவது"
]

WEAK_DOCTOR_HINTS = [
    "injection",
    "temperature",
    "check"
]

PATIENT_HINTS = [
    "எனக்கு",
    "காய்ச்சல்",
    "தலைவலி",
    "வாந்தி",
    "தூக்கம்",
    "வலி",
    "மாத்திரை",
    "dolo",
    "போட்டேன்",
    "body pain",
    "fever"
]

QUESTION_PATTERNS = [
    "இருக்கா",
    "உங்களுக்கு",
    "எந்த",
    "எப்போ",
    "பார்த்தீங்க",
    "எடுத்தீங்க",
    "feel ஆகுதா"
]


def extract_features(entries):

    speakers = defaultdict(str)

    for entry in entries:

        speaker = str(entry["speaker_id"])

        speakers[speaker] += (
            " " + entry["transcript"]
        )

    results = {}

    for speaker, text in speakers.items():

        text_lower = text.lower()

        strong_doctor_hits = sum(
            1
            for keyword in STRONG_DOCTOR_HINTS
            if keyword.lower() in text_lower
        )

        weak_doctor_hits = sum(
            1
            for keyword in WEAK_DOCTOR_HINTS
            if keyword.lower() in text_lower
        )

        patient_hits = sum(
            1
            for keyword in PATIENT_HINTS
            if keyword.lower() in text_lower
        )

        question_count = 0

        for pattern in QUESTION_PATTERNS:
            question_count += text_lower.count(
                pattern.lower()
            )

        results[speaker] = {
            "strong_doctor_hits": strong_doctor_hits,
            "weak_doctor_hits": weak_doctor_hits,
            "patient_hits": patient_hits,
            "question_count": question_count,
            "text": text
        }

    return results
# result = extract_features(entries)
# print(result)