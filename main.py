"""ETH tomorrow: one sharp price call.

Deterministic, no network, no input. The call is a fixed constant:
one predicted ETH price for tomorrow plus one short reason.
"""

import os

PRICE_CALL = "ETH tomorrow: $1,445 \u2014 oversold bounce off the $1,400 floor after a 13% weekly slide."

MAX_LENGTH = 200


def resolve_output_path() -> str:
    """Return the entry.txt path from MAKEFUN_OUTPUT_DIR.

    The variable may be a directory or a full file path; a value
    ending in .txt is treated as the file path itself.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if output_dir.endswith(".txt"):
        path = output_dir
        directory = os.path.dirname(path)
    else:
        directory = output_dir
        path = os.path.join(directory, "entry.txt")
    if directory:
        os.makedirs(directory, exist_ok=True)
    return path


def main() -> None:
    line = PRICE_CALL
    if not line:
        raise ValueError("price call must not be empty")
    if len(line) >= MAX_LENGTH:
        raise ValueError(
            f"price call is {len(line)} characters, must be under {MAX_LENGTH}"
        )
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
