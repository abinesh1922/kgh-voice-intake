from services.role_classifier.feature_extractor import extract_features
from services.role_classifier.rule_engine import calculate_role_score

import json

# with open("../../sarvam_output/new-audio.wav.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# entries = data["diarized_transcript"]["entries"]

def classify_roles(entries):

    features = extract_features(
        entries
    )

    print(
        "Extracted features:",
        features
    )

    scores = calculate_role_score(
        features
    )

    print(
        "Calculated scores:",
        scores
    )

    speakers = list(scores.keys())

    if len(speakers) != 2:

        raise ValueError(
            "Expected exactly 2 speakers"
        )

    s1 = speakers[0]
    s2 = speakers[1]

    s1_doctor = scores[s1]["doctor_score"]
    s2_doctor = scores[s2]["doctor_score"]

    if s1_doctor > s2_doctor:

        doctor = s1
        patient = s2

    else:

        doctor = s2
        patient = s1

    doctor_strength = (
        scores[doctor]["doctor_score"]
    )

    patient_strength = (
        scores[patient]["patient_score"]
    )

    noise = (

        scores[doctor]["patient_score"]

        +

        scores[patient]["doctor_score"]
    )

    confidence = (

        doctor_strength
        +
        patient_strength

    ) / (

        doctor_strength
        +
        patient_strength
        +
        noise
    )

    return {

        "doctor_speaker": doctor,

        "patient_speaker": patient,

        "confidence": round(
            confidence,
            2
        )
    }