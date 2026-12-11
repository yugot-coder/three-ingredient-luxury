"""Write the 3-ingredient recipe line to /output/entry.txt (make.fun entry)."""
import os

LINE = (
    "Potato gnocchi, butter, fresh sage: fry undisturbed 3 minutes in nutty "
    "brown butter \u2014 crisp-gold shells, pillowy centers, shattering sage; "
    "trattoria luxury."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
