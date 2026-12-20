"""make.fun one-line text entry: Wi-Fi dies, backup plan."""

import os

ENTRY_TEXT = (
    "When the Wi-Fi dies, I switch my phone to airplane mode, light a candle, "
    "and formally introduce myself to the strangers who apparently live in my "
    "house and also know where the snacks are."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
