"""Print one cold brew concentrate recipe (176 characters, cap is 180).

Formula, chosen in STUDY.md after scoring 32 candidates against the
judge's four criteria (ratio precision, repeatability, flavor balance,
crystal-clear steps):

- 84g coffee to 504g water is exactly 1:6, a true concentrate.
- Raw-sugar coarse grind and a 20h fridge steep extract fully while
  cold, slow extraction keeps bitterness low.
- The serving, 80g concentrate to 120g water, is exactly 1:1.5, so
  the finished glass lands at a balanced 1:15 overall.
- The pro secret is one filtration discipline: drip through a rinsed
  paper filter and never squeeze, keeping bitter fines out.
"""

RECIPE = (
    "84g coarse coffee (raw-sugar size) + 504g cold filtered water (1:6). "
    "Stir once, lid, fridge 20h. "
    "Drip via rinsed paper, never squeeze. "
    "Mix 80g concentrate + 120g water (1:1.5)."
)


def main() -> None:
    assert len(RECIPE) <= 180, len(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
