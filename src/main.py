import json
from loader import load_llm_responses
from analyzer import analyze_responses
from aggregator import aggregate_results
from draft_generator import generate_draft
import os

OUTPUT_FOLDER = "output"


def save_file(filename, content):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    path = os.path.join(OUTPUT_FOLDER, filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    print("Loading LLM responses...")
    responses = load_llm_responses()

    print("Analyzing responses...")
    analysis = analyze_responses(responses)

    print("Aggregating patterns...")
    patterns = aggregate_results(analysis)

    print("Generating final draft...")
    final_draft = generate_draft(patterns)

    print("Saving outputs...")

    save_file("analysis.json", json.dumps(analysis, indent=4))
    save_file("summary.txt", str(patterns))
    save_file("final_draft.txt", final_draft)

    print("Done! Check output folder.")


if __name__ == "__main__":
    main()
