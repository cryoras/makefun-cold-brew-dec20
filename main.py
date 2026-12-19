import os

# 100g coffee to 800g water is a 1:8 concentrate; diluted 1:1 the cup lands at 1:16.
# Sifting out the bitter fines before weighing keeps the dose exact and cuts bitterness.
# Never squeezing the paper filter keeps bitter tannins and sediment out of the cup.
ENTRY = "Sift bitter fines, weigh 100g coarse coffee, sea-salt size. Add 800g 20°C water (1:8) in jar, stir once, steep 14h. Paper-filter, never squeeze. Dilute 1:1 water/milk on ice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
