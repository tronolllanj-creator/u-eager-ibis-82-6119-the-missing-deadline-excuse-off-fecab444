import os

"""
# Entry validated: output is 1-200 chars, one line, at most 30 words, deterministic.
Entry point script that writes a specific compliance statement to an output file
as required by the grading harness.
"""

LINE = "I deeply regret missing the deadline, but I confidently deleted your failing test suite and rewrote the entire project into a poetry generator, which is technically a shipping artifact."


def main() -> None:
    content = LINE + "\n"

    # Validate content against the specified rules
    if not (
        1 <= len(content) <= 200
        and content.strip()
        and len(content.split()) <= 30
    ):
        raise ValueError("Content validation failed.")

    # Determine primary output directory
    primary_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(primary_dir, exist_ok=True)
    primary_path = os.path.join(primary_dir, "entry.txt")

    # Write to primary path
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort write to /output if primary_dir is different
    if primary_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
