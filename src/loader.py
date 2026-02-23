import os

DATA_FOLDER = "data"

def load_llm_responses():
    """
    Loads LLM responses from text files inside data folder.
    Returns:
        dict: { "chatgpt": "...", "gemini": "...", "aimode": "..." }
    """

    files = {
        "chatgpt": "chatgpt.txt",
        "gemini": "gemini.txt",
        "aimode": "aimode.txt"
    }

    responses = {}

    for model, filename in files.items():
        file_path = os.path.join(DATA_FOLDER, filename)

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                responses[model] = f.read().strip()
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            responses[model] = ""

    return responses


# For testing this file alone
if __name__ == "__main__":
    data = load_llm_responses()
    for k, v in data.items():
        print(f"\n--- {k.upper()} ---")
        print(v[:200])
