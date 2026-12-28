
"""A safe utility for organizing files by extension."""

from pathlib import Path
import shutil
import argparse


FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp"},
}


def get_category(file_path):
    """Return the category for a file."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    """Avoid overwriting existing files."""
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(source_dir, destination_dir=None, dry_run=True):
    """Organize files into category folders."""

    source = Path(source_dir).resolve()

    if not source.exists() or not source.is_dir():
        raise ValueError("Source directory does not exist.")

    destination = (
        Path(destination_dir).resolve()
        if destination_dir
        else source / "Organized"
    )

    if source == destination or source in destination.parents:
        if source == destination:
            raise ValueError("Source and destination cannot be identical.")

    if destination in source.parents:
        raise ValueError("Destination cannot be inside the source directory.")

    results = []

    for file_path in source.iterdir():
        if not file_path.is_file():
            continue

        category = get_category(file_path)
        target_folder = destination / category
        target_file = get_unique_path(
            target_folder / file_path.name
        )

        results.append({
            "source": str(file_path),
            "destination": str(target_file),
            "category": category,
        })

        if not dry_run:
            target_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file_path), str(target_file))

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Organize files by their extensions."
    )

    parser.add_argument("source", help="Folder containing files")
    parser.add_argument(
        "--destination",
        help="Folder where organized files will be placed"
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files instead of previewing"
    )

    args = parser.parse_args()

    try:
        results = organize_files(
            args.source,
            args.destination,
            dry_run=not args.apply
        )

        for item in results:
            print(
                f"{item['category']}: "
                f"{Path(item['source']).name} -> "
                f"{item['destination']}"
            )

        if not args.apply:
            print("\nPreview only. Use --apply to move files.")
        else:
            print(f"\nSuccessfully organized {len(results)} files.")

    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
