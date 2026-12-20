import os

TEXT = (
    "I die at the climax because your neighbor pays me in exposure "
    "to stream his 4K aquarium through your wall."
)


def write_entry():
    folders = ("/output", "output")
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            pass
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    write_entry()
