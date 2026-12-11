from pathlib import Path

PARTS = [
    "Brown butter, torn sourdough, flaky salt: ",
    "fry the bread in the nutty butter until the edges shatter, ",
    "finish with salt \u2014 it tastes like a $28 restaurant small plate.",
]


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(PARTS), encoding="utf-8")


if __name__ == "__main__":
    main()
