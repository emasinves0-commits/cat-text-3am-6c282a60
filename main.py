import os

# The cat delivered a gift at 2:15, waited 45 minutes in silence, and is
# now filing a formal charge. One line, 117 of the 120 characters allowed.
LINE = (
    "i left a dead moth on your pillow at 2:15. "
    "you haven't acknowledged it. "
    "i am considering this a failure of gratitude."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
