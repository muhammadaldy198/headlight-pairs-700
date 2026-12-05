import os

# One line, one lawful plan: split the stake, price the pair, name the fallback.

LINE = "Spend $15 on a headlight-restoration kit, $5 on tape/cloths, $5 on flyers; demo one light free at six used-car lots, charge $25/pair, reinvest $30 in kits, do 28 pairs in six days for $700; if lots refuse, offer drivers $20/pair."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
