"""Write one cookable pancake recipe line to /output/entry.txt."""

import os

LINE = "250g flour, 2tsp baking powder, ½tsp soda, pinch salt; stir 300ml buttermilk, yolk, 30g melted butter till lumpy, rest 10min, fold whipped white; medium-low pan, flip when bubbles pop/edges set, 1min."


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
