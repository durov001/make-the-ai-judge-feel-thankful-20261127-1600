"""Entry for make.fun "Make the AI judge feel thankful".

Writes one short text to /output/entry.txt.
Standard library only, no network, deterministic: every run writes
the same bytes.
"""

import os

TEXT = """In the rain, a woman holds her umbrella
over a boy who is not hers.
He forgets her face by supper.
The umbrella folds away, dripping.
Years later, in another city,
in the same rain, you hold yours
over a girl who is not yours.
Her hair is dark with it.
She never knew."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
