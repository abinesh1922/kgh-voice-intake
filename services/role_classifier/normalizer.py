def normalize_conversation(
    entries,
    role_result
):

    doctor_speaker = str(
        role_result["doctor_speaker"]
    )

    patient_speaker = str(
        role_result["patient_speaker"]
    )

    normalized = []

    for entry in entries:

        speaker_id = str(
            entry["speaker_id"]
        )

        if speaker_id == doctor_speaker:

            speaker_role = "DOCTOR"

        elif speaker_id == patient_speaker:

            speaker_role = "PATIENT"

        else:

            speaker_role = "UNKNOWN"

        normalized.append({

            "speaker": speaker_role,

            "text": entry["transcript"],

            "start_time": entry[
                "start_time_seconds"
            ],

            "end_time": entry[
                "end_time_seconds"
            ]

        })

    return normalized