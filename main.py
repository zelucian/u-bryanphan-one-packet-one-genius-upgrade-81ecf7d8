"""One Packet, One Genius Upgrade entry.

Writes a single vivid sentence, no longer than 180 characters, naming
the one best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl, to entry.txt.

Standard library only. No network access at runtime: the sentence is a
fixed researched constant, embedded below.
"""

import os

# --- The entry sentence (179 characters, one sentence) --------------------
# Upgrade: mount the broth with cold butter off the heat (monter au
# beurre). The cold butter emulsifies into the hot, salty broth instead
# of melting into a greasy slick, so the broth turns glossy and coats
# the noodles like a sauce, its buttered aroma rising off the steam
# while the fat rounds the salt. A classical chef technique, applied
# to a packet of instant noodles.
ENTRY_TEXT = (
    "Off the heat, whisk a knob of cold butter into the steaming broth "
    "until it turns glossy and silk-coats each strand, its buttered "
    "aroma rising, salt mellowed, rich to the last sip."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
