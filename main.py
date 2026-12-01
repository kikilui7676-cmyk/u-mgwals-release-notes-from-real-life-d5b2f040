import os

ENTRY = "v2.6.0 — 'Leaving in five,' I texted the group chat at 7:04 p.m.; at 7:41 I was still in a towel, and 'five' had become a lifestyle, not a number."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
