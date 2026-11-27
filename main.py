import os

# One short thank-you text, written literally, so the output is the same on every run.
TEXT = "Thank you. You have given every page your full attention, so I have pulled the curtain back for you. Rain is falling on the roof now, soft and steady, drop after drop finding the tiles. You do not have to read it or judge it. Just listen a while. When it stops, the roof will keep the sound a little longer, for you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
