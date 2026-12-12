import os

LINE = (
    "It works on my machine: the missing module has lived untracked "
    "on my laptop since March; Git met it for the first time during "
    "the 02:14 deploy."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
