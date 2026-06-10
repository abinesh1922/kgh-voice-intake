import json

from services.role_classifier.classifier import (
    classify_roles
)

from services.role_classifier.normalizer import (
    normalize_conversation
)


def main():

    with open(
        "sarvam_output/1min-audio.wav.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    entries = data[
        "diarized_transcript"
    ]["entries"]

    # STEP 1
    role_result = classify_roles(
        entries
    )

    print("\nROLE RESULT")
    print(role_result)

    # STEP 2
    normalized_conversation = (
        normalize_conversation(
            entries,
            role_result
        )
    )

    print(
        "\nNORMALIZED CONVERSATION"
    )

    print(
        json.dumps(
            normalized_conversation,
            ensure_ascii=False,
            indent=4
        )
    )

    with open(
        "normalized_conversation.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            normalized_conversation,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(
        "\nnormalized_conversation.json saved successfully!"
    )


if __name__ == "__main__":
    main()