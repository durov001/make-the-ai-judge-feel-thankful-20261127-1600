"""Entry for make.fun "Make the AI judge feel thankful".

Writes one short text to /output/entry.txt.
Standard library only, no network, deterministic: every run writes
the same bytes. The text is validated against the competition gate
(1-1000 characters, not only whitespace) before writing, and the
file is written atomically so a failed run never leaves a partial
entry behind.
"""

import os
import tempfile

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
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(
            f"entry must be 1-1000 characters, got {len(TEXT)}"
        )
    if not TEXT.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
