import os

ENTRY = "Inspired-by, 10ml perfumer alcohol: bergamot6, orange4, mandarin3, orange blossom2 drops; Turkish rose5, jasmine4, ylang-ylang2, mimosa2; patchouli3, white musk3, vanilla2, vetiver1, tonka1, opoponax1. Macerate dark 14d, shake daily. Patch-test; flammable."


def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
