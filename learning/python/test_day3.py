import unittest

from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout
from io import StringIO

from day3 import count_statistics, load_status_codes, percentage


class TestStatistics(unittest.TestCase):
	def test_counts_code_categories(self):
		codes = [100, 199, 200, 299, 302, 399, 404, 499, 500, 599]

		result = count_statistics(codes)

		self.assertEqual(result, (2, 2, 2, 2, 2))

	def test_empty_list_has_zero_counts(self):
		self.assertEqual(count_statistics([]), (0, 0, 0, 0, 0))

	def test_percentage(self):
		self.assertEqual(percentage(3, 8), 37.5)

	def test_percentage_for_zero_total(self):
		self.assertEqual(percentage(0, 0), 0)

	def test_load_status_codes_from_file(self):
		with TemporaryDirectory() as temp_dir:
			file_path = Path(temp_dir) / "codes.txt"
			file_path.write_text("200\n404\n503\n", encoding="utf-8")

			result = load_status_codes(file_path)

		self.assertEqual(result, [200, 404, 503])

	def test_missing_file_exits_with_code_1(self):
		with TemporaryDirectory() as temp_dir:
			missing_path = Path(temp_dir) / "missing.txt"
			output = StringIO()

			with redirect_stdout(output):
				with self.assertRaises(SystemExit) as error:
					load_status_codes(missing_path)

		self.assertEqual(error.exception.code, 1)
		self.assertIn("Ошибка: файл не найден", output.getvalue())

	def test_load_status_codes_skips_invalid_lines(self):
		with TemporaryDirectory() as temp_dir:
			file_path = Path(temp_dir) / "codes.txt"
			file_path.write_text("200\nabc\n999\n503\n", encoding="utf-8")

			output = StringIO()
			with redirect_stdout(output):
				result = load_status_codes(file_path)

		self.assertEqual(result, [200, 503])
		self.assertIn("Строка 2", output.getvalue())
		self.assertIn("Строка 3", output.getvalue())


if __name__ == "__main__":
	unittest.main()
