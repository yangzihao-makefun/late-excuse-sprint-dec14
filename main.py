import os

# Late-excuse sprint entry: the keys as a union.
# Everyone has dug through a couch while a bus, a
# train or a meeting left without them; giving the
# keys a sit-in and a negotiation makes the delay
# a labour dispute instead of a personal failure.
# One sentence, one image, no explanation needed.
# Revision: the bus leaving is the final beat.
LINE = (
    "I left on time; my house keys staged a sit-in inside the "
    "couch and negotiated until the bus left without me."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
