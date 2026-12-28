
import tempfile
import unittest
from pathlib import Path

from tools.file_organizer import (
    get_category,
    get_unique_path,
    organize_files,
)


class TestFileOrganizer(unittest.TestCase):

    def test_image_category(self):
        self.assertEqual(
            get_category(Path("photo.jpg")), "Images"
        )

    def test_document_category(self):
        self.assertEqual(
            get_category(Path("report.pdf")), "Documents"
        )

    def test_unknown_category(self):
        self.assertEqual(
            get_category(Path("data.xyz")), "Others"
        )

    def test_case_insensitive_extension(self):
        self.assertEqual(
            get_category(Path("PHOTO.PNG")), "Images"
        )

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            file = source / "photo.jpg"
            file.write_text("test")

            results = organize_files(source, dry_run=True)

            self.assertEqual(len(results), 1)
            self.assertTrue(file.exists())

    def test_file_organization(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            file = source / "photo.jpg"
            file.write_text("test")

            organize_files(source, dry_run=False)

            self.assertTrue(
                (source / "Organized" / "Images" / "photo.jpg").exists()
            )

    def test_unique_filename(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            original = folder / "photo.jpg"
            original.write_text("first")

            duplicate = get_unique_path(original)

            self.assertEqual(duplicate.name, "photo_1.jpg")


if __name__ == "__main__":
    unittest.main()
