"""Robot Dog Buried the Pie: one mince-pie excuse, cap-checked."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 150  # brief cap is 160; margin kept on purpose


def load_line() -> str:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line, "the excuse is a single line"
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    assert "robot dog" in line, "the robot takes the blame"
    assert "mince pie" in line, "the pie stays in the scene"
    assert line.endswith("confessed."), "the strongest word closes the line"
    return line


def run() -> None:
    line = load_line()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
