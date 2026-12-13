import os

LINE = (
    "Ibu's soto ayam — steaming golden turmeric broth, shredded chicken, crispy "
    "shallots — tastes like home because lime is squeezed at the table, never "
    "the pot: 'Lime hates waiting,' she'd say."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
