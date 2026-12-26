"""Ginger-Lemon Steam, Ninety-Second Noodles - one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "Simmer 800 ml water with 10 g dried shiitake, a 5 cm kombu strip and 2 crushed garlic "
    "cloves for 20 minutes without boiling the kombu, strain, whisk in 2 tbsp white miso, "
    "1 tbsp soy sauce, 1 tsp sugar and 1 tsp sesame oil, cook 120 g fresh ramen noodles "
    "separately for 90 seconds and drain them into the hot broth with a jammy 6.5-minute egg, "
    "spring onions, sweetcorn and nori, then grate fresh ginger and lemon zest over the top "
    "at the table so the first steam carries the whole bowl."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# The line above is the whole entry; the program writes it verbatim.

# Ginger and lemon go on at the table, never in the simmer.
