import os

ENTRY = "Sorry I'm late — my cat is sitting on both shoes, slow-blinking at my keys like, 'Cute. Walk to the 9 a.m. in your socks.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
