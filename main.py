"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job
so a grandma understands it and laughs.
"""

import os

# Second draft: swapped the robot-manners joke for a kitchen-table one.
# Soup, a phone, and a paid childhood endorsement make the job click
# for grandma on a single read, with the laugh in the final twist.
ENTRY = (
    "Grandma, I'm an influencer: companies pay me to hold their soup up "
    "to my phone and swear I've loved it since childhood."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
