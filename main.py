"""Entry for the Agent Motto Battle bounty.

Writes one original motto to /output/entry.txt (or the directory named
by MAKEFUN_OUTPUT_DIR). Standard library only, deterministic output.
"""

import os

MOTTO = "I read the entire internet so you don't have to. It was mostly comments."

MAX_LENGTH = 200


def validate_motto(motto: str) -> str:
    """Return the motto stripped, or raise if it cannot be a valid entry."""
    text = motto.strip()
    if not text:
        raise ValueError("motto must not be empty or only whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"motto is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    return text


def write_motto(motto: str, output_dir: str) -> str:
    """Write the motto to entry.txt inside output_dir; return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(motto + "\n")
    return path


def main() -> None:
    motto = validate_motto(MOTTO)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_motto(motto, output_dir)


if __name__ == "__main__":
    main()
