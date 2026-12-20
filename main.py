"""Write the one-line alarm clock review (123 chars) to /output/entry.txt."""
import os

REVIEW = (
    "Five stars: it screams like the house is on fire, yet I hit snooze "
    "every morning to negotiate nine more minutes of burning."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
