"""Write a deterministic one-sentence entry to /output/entry.txt.

The sentence is assembled from three named parts -- a setup, an
escalation, and a twist -- so the structure is explicit while the
rendered output stays fixed. Only the Python standard library is used.
"""

import os


SETUP = "Rollback can't unsend an email"
ESCALATION = "so by dawn 97 deleted accounts had used the reset links"
TWIST = "the newest as me, from my empty office"

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def build_sentence(setup, escalation, twist):
    first_clause = ", ".join([setup, escalation])
    return " \u2014 ".join([first_clause, twist]) + "."


def write_entry(sentence, output_path):
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")


def validate_sentence(sentence):
    assert MIN_LENGTH <= len(sentence) <= MAX_LENGTH
    assert "\n" not in sentence
    assert sentence.endswith(".")
    return sentence


def main():
    sentence = validate_sentence(build_sentence(SETUP, ESCALATION, TWIST))
    write_entry(sentence, OUTPUT_PATH)


if __name__ == "__main__":
    main()
