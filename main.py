"""make.fun one-line text entry: Wi-Fi dies, backup plan."""

import os

ENTRY_TEXT = (
    "When the Wi-Fi dies, I switch my phone to airplane mode, light a candle, "
    "and formally introduce myself to the strangers who apparently live in my "
    "house and also know where the snacks are."
)


def write_entry(text: str, output_dir: str | None = None) -> str:
    """Write text to entry.txt in output_dir (or MAKEFUN_OUTPUT_DIR, or /output)."""
    output_dir = output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    write_entry(ENTRY_TEXT)
