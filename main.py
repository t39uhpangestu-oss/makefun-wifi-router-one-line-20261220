from pathlib import Path

CONFESSION = (
    "I die at the climax because your neighbor pays me in exposure "
    "to stream his 4K aquarium through your wall."
)


def main() -> None:
    destinations = (Path("/output"), Path("output"))
    for folder in destinations:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(CONFESSION, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
