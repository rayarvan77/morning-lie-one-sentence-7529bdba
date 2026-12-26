"""Save the one morning sentence this bounty asks for."""

import pathlib

SENTENCE = (
    "Every morning over the chipped blue mug, while the kettle clicks "
    "off, I tell myself today I'll answer every message before it "
    "needs an apology, and I almost believe me."
)


def run() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    run()
