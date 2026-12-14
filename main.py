"""Writes the one-line honest excuse entry."""
import os

ENTRY = "Honestly? I opened the file every day this week, stared at it, and closed it — I wasn't stuck, I was just hoping Future Me would be braver. He wasn't. It's half done, and you'll have the rest tomorrow morning."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
