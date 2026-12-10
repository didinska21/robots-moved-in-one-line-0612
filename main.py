from pathlib import Path


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "My car chooses the route, the playlist, and the parking spot; I just sit in the driver's seat holding the wheel for morale.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
