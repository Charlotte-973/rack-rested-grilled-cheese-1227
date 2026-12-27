import os

# Revised for concreteness: slice count, cheese weight, mayo on both
# outsides, and the rack-rest trick that keeps the crust crisp.
LINE = (
    "Mayo both outsides of 2 thick sourdough slices, fill with 60g grated "
    "aged cheddar-Gruyère and Dijon, cook low 3 min per side till deep gold, "
    "rest 1 min on a rack so steam can't sog the crust."
)
assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
