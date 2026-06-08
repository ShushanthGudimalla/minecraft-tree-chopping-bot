from __future__ import annotations

import argparse
import csv
import random
import shutil
from pathlib import Path

IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".bmp",
    ".tif",
    ".tiff",
}


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def collect_images(source_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in source_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def prepare_dataset(
    source_dir: Path,
    output_dir: Path,
    prefix: str,
    digits: int,
    start_index: int,
    seed: int | None,
    move_files: bool,
) -> None:
    if not source_dir.exists():
        raise FileNotFoundError(f"Source folder not found: {source_dir.resolve()}")

    images = collect_images(source_dir)
    if not images:
        raise RuntimeError(f"No images found in: {source_dir.resolve()}")

    rng = random.Random(seed)
    rng.shuffle(images)

    output_images_dir = output_dir / "images"
    output_images_dir.mkdir(parents=True, exist_ok=True)

    operation = shutil.move if move_files else shutil.copy2
    mapping_path = output_dir / "mapping.csv"

    with mapping_path.open("w", newline="", encoding="utf-8") as mapping_file:
        writer = csv.writer(mapping_file)
        writer.writerow(["old_image", "new_image"])

        for offset, image_path in enumerate(images):
            index = start_index + offset
            new_name = f"{prefix}{index:0{digits}d}{image_path.suffix.lower()}"
            new_path = output_images_dir / new_name

            if new_path.exists():
                raise RuntimeError(f"Collision: {new_path} already exists")

            operation(str(image_path), str(new_path))
            writer.writerow([str(image_path), str(new_path)])

    action = "Moved" if move_files else "Copied"
    print(f"{action} {len(images)} image(s).")
    print(f"Output folder: {output_images_dir.resolve()}")
    print(f"Mapping file:  {mapping_path.resolve()}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Shuffle and sequentially rename Minecraft screenshots."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path("minecraft_screenshots"),
        help="Folder containing screenshots to prepare.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("shuffled_screenshots"),
        help="Output dataset folder.",
    )
    parser.add_argument("--prefix", default="img_", help="Filename prefix.")
    parser.add_argument(
        "--digits",
        type=positive_int,
        default=6,
        help="Zero-padding width for output filenames.",
    )
    parser.add_argument(
        "--start-index",
        type=positive_int,
        default=1,
        help="First output image index.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Shuffle seed. Use --seed-random for a different order each run.",
    )
    parser.add_argument(
        "--seed-random",
        action="store_true",
        help="Ignore --seed and use system randomness.",
    )
    parser.add_argument(
        "--move",
        action="store_true",
        help="Move files instead of copying them.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    prepare_dataset(
        source_dir=args.source,
        output_dir=args.output,
        prefix=args.prefix,
        digits=args.digits,
        start_index=args.start_index,
        seed=None if args.seed_random else args.seed,
        move_files=args.move,
    )


if __name__ == "__main__":
    main()
