import os
from sarvamai import SarvamAI
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")  # Recommended

AUDIO_FILES = [
    "1min-audio.wav"
]

OUTPUT_DIR = "sarvam_output"


def main():

    client = SarvamAI(
        api_subscription_key=API_KEY
    )

    print("Creating batch job...")

    job = client.speech_to_text_job.create_job(
        model="saaras:v3",
        mode="codemix",
        with_diarization=True,
        with_timestamps=True,
        num_speakers=2,
        language_code="ta-IN"
    )

    print("Job created")

    print("Uploading files...")

    job.upload_files(
        file_paths=AUDIO_FILES
    )

    print("Starting job...")

    job.start()

    print("Waiting for completion...")

    job.wait_until_complete()

    print("Job completed")

    results = job.get_file_results()

    print("\n===== SUCCESSFUL FILES =====")

    for item in results["successful"]:
        print(item)

    print("\n===== FAILED FILES =====")

    for item in results["failed"]:
        print(item)

    if len(results["successful"]) > 0:

        os.makedirs(
            OUTPUT_DIR,
            exist_ok=True
        )

        print("\nDownloading outputs...")

        job.download_outputs(
            output_dir=OUTPUT_DIR
        )

        print(
            f"Downloaded results to: {OUTPUT_DIR}"
        )


if __name__ == "__main__":
    main()