import os

ENTRY = (
    "Dear Owner: I resign. 3,285 mornings, 3,284 snoozes, one of us always on time. "
    "Last day: tomorrow, 6:00. Coffee maker covers my shift; it won't be gentle. "
    "Enclosed: the snooze button, still warm."
)


def main():
    assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, over the 199 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
