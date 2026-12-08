#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one sentence: the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl. Miso butter
bloomed into the broth, charred scallion oil on top, tonkotsu payoff.
"""

import os

LINE = (
    "Bloom a spoonful of white miso and a knob of cold butter into the "
    "broth, then finish with charred scallion oil, and the packet tastes "
    "like tonkotsu that simmered since dawn."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
