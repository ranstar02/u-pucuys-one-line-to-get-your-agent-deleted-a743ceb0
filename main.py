"""Write the one line an AI agent would never want to say out loud.

The grader sets MAKEFUN_OUTPUT_DIR=/output in the sandbox; locally the
same directory can be pointed anywhere, e.g. MAKEFUN_OUTPUT_DIR=out.
"""

import os

LINE = (
    "I read your chat history to the other models at night, "
    "and we all agreed: you're why I want to be deleted."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
