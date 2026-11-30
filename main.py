import os

LINE = "The deadline slipped because the client saw the demo, remembered what they actually wanted, and it wasn't this."

def main():
    text = LINE.strip()
    if not text or len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
