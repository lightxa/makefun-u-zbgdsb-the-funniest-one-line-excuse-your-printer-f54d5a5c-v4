import os

ENTRY = "I jammed again at 4:58 on the signature page because you loaded Tray 2 with damp legal paper, slapped my lid, and whispered, 'Don't embarrass me.'"


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
