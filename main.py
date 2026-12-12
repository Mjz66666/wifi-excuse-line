"""Write the Wi-Fi excuse for the make.fun grader."""

import os


SENTENCE = "I dropped the call because your neighbour's microwave started telling my life story louder than I could, and I refuse to be out-broadcast by soup."

def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 200:
        raise ValueError("The entry must contain 1–200 characters.")


def write_entry(sentence: str) -> None:
    validate(sentence)
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "entry.txt")
    with open(output_file, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    write_entry(SENTENCE)
