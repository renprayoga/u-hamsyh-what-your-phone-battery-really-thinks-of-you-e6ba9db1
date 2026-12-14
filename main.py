"""One line from a phone battery at 3%, judging its owner."""

import os
from pathlib import Path

LINE = (
    "3% left. You ignored three low-battery warnings to watch a man "
    "pressure-wash a driveway for eleven minutes. Honestly? Worth it. "
    "Goodbye."
)


def main() -> None:
    targets = {Path("/output")}
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.add(Path(env_dir))
    written = False
    for out in targets:
        try:
            out.mkdir(parents=True, exist_ok=True)
            (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            written = True
        except OSError:
            continue
    if not written:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        (local / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
