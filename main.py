import os

LINE = (
    "BTC $49,640 Friday 18 Dec: monthly options expiry that day pins spot "
    "toward the $50,000 strike after the $40,788 flush cleared leveraged longs."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
