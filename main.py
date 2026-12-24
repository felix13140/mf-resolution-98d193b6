import os

TEXT = (
    "Resolution: no doomscrolling in 2026. "
    "Broke it at 12:04 AM liking my ex's 'new year, new me' gym selfie."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()