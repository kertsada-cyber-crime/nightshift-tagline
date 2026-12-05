# main.py — Nightshift tagline entry (Python 3.13, standard library only).
#
# Writes one tagline to /output/entry.txt. No network, deterministic:
# every run writes the same bytes. Outside the grader, the environment
# variable MAKEFUN_OUTPUT_DIR stands in for /output.
#
# The tagline (14 words, 91 characters):
#   Nightshift: real x402 agent payments, counted on-chain — $215 a day,
#   corrections in public.

import os

TAGLINE = (
    "Nightshift: real x402 agent payments, counted on-chain "
    "\u2014 $215 a day, corrections in public."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = TAGLINE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
