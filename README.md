# The Perfect Iced Matcha Latte, in Grams

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/kkker-yeran/makefun-iced-matcha/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/kkker-yeran/makefun-iced-matcha/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A tiny Python program that writes one original iced matcha latte recipe, measured in grams, with whisking and layering steps.

## The entry

> The Perfect Iced Matcha Latte
> Ceremonial matcha: 4 g
> Water at 75°C: 60 g
> Whole milk, cold: 180 g
> Honey or agave: 12 g
> Ice: 120 g
>
> 1. Sift the matcha into a bowl to break up clumps.
> 2. Add the 75°C water (never boiling; it turns bitter) and whisk in a fast W motion for 20-30 seconds, until glossy foam forms.
> 3. Stir the sweetener into the warm matcha so it fully dissolves.
> 4. Fill a glass with ice and pour in the cold milk.
> 5. Slowly pour the matcha over the back of a spoon for clean layers. Stir before drinking.
>
> Ratio tip: whisk at 1:15 matcha-to-water, then use 1:3 concentrate-to-milk so it stays vivid, not milky-pale.

628 characters (limit: 900).

## Usage

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt`, sets the file mode to
`0644`, and prints the entry to stdout. To write somewhere else:

```bash
python3 main.py --output ./entry.txt
```

## Validation

Before writing, the program checks that the entry is non-empty and is at most 900 characters. If validation fails it exits with a non-zero status and writes nothing.

## Requirements

Python 3, standard library only.

## License

MIT — see [LICENSE](LICENSE).
