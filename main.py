import os

RECIPE = (
    "A bright fruity floral inspired by J'adore, for one 30 ml spray bottle, built at a kitchen table with perfume grade accords for each named note. "
    "Base: 10 drops musk, 8 drops vanilla, 6 drops cedar, 5 drops blackberry and 20 g perfumer's alcohol, swirl 1 minute. "
    "Heart: 5 drops jasmine, 4 drops lily of the valley, 4 drops tuberose, 3 drops freesia, 3 drops rose, 2 drops orchid, 2 drops plum and 2 drops violet, swirl 1 minute. "
    "Top: 6 drops pear, 5 drops melon, 5 drops peach, 4 drops mandarin, 4 drops magnolia and 3 drops bergamot, swirl 1 minute. "
    "Macerate 4 weeks in a dark cupboard, shake gently twice a week, then chill 24 hours and filter if cloudy. "
    "Patch test one drop on your inner forearm and wait 24 hours before first wear."
)

LIMIT = 900
OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    text = RECIPE
    assert text == text.strip(), "recipe must not have leading or trailing space"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} characters is outside 1 to {LIMIT}"

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, OUTPUT_NAME), "w", encoding="utf-8") as handle:
        handle.write(text)

    print(text)
    print(f"{len(text)} characters")


if __name__ == "__main__":
    main()
