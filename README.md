# Sum up 29 November's world news in one image

![make.fun bounty](https://make.fun/badge/news-image-20261129.svg)
![rank](https://make.fun/badge/news-image-20261129/tenma325/news-image-20261129/rank.svg)
![reward](https://make.fun/badge/news-image-20261129/tenma325/news-image-20261129/reward.svg)

Entry for the make.fun bounty [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129) ($100 prize pool).

## The six stories

1. A magnitude 5.0 earthquake off Manhattan Beach rattled Los Angeles, forced a landing abort at LAX and set off dozens of aftershocks.
2. An explosives-depot blast next to a school in Afghanistan's Kunar province killed 10 pupils and injured about 110.
3. Netanyahu offered a unity government with a rotating premiership, letting Eisenkot serve first.
4. Spain voted in a snap general election, Sánchez's Socialists against the PP and Vox.
5. At least 14 people died on a migrant boat bound for the Canary Islands.
6. A Xi–Kim summit in China in early December was floated.

## Running the entry

```bash
python3 main.py
```

The program copies `entry.png` to `/output/entry.png` byte-for-byte (set the `ENTRY_OUTPUT_PATH` environment variable to override the destination).

## Limits

The image is a 1024x1024 PNG, under 1 MiB. The shipped file is exactly 692,923 bytes, and the program checks that size before delivering, so what arrives is always the authored picture and never a re-encode.

## License

MIT — see LICENSE.
