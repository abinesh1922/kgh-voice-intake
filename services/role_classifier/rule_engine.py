def calculate_role_score(features):

    scores = {}

    for speaker, data in features.items():

        doctor_score = (

            data["strong_doctor_hits"] * 5

            +

            data["weak_doctor_hits"] * 2

            +

            data["question_count"] * 3
        )

        patient_score = (

            data["patient_hits"] * 4
        )

        scores[speaker] = {

            "doctor_score": doctor_score,

            "patient_score": patient_score
        }

    return scores