"""Write this entry's one-line haunted server room sign to entry.txt."""

import os

ENTRY = "DO NOT ENTER: the ghost in rack 4 reboots the servers when nobody laughs at his knock-knock jokes."

# Guard: refuse to write a blank entry — an empty line fails the bounty gate.
if not ENTRY.strip():
    raise ValueError("ENTRY must not be empty")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
