import unittest

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from day5 import load_config, validate_config


class TestValidationConfig(unittest.TestCase):
	def test_valid_config(self):
		config = {"url": "https://example.com/", "timeout": 5}

		result = validate_config(config)

		self.assertEqual(result, ("https://example.com/", 5))


	def test_rejects_url_without_http_scheme(self):
		config = {"url": "ftp://example.com/", "timeout": 5}

		with self.assertRaises(ValueError):
			validate_config(config)

	def test_rejects_zero_timeout(self):
		config = {"url": "https://example.com/", "timeout": 0}

		with self.assertRaises(ValueError):
			validate_config(config)

	def test_rejects_boolean_timeout(self):
		config = {"url": "https://example.com/", "timeout": True}

		with self.assertRaises(ValueError):
			validate_config(config)

	def test_load_valid_json_file(self):
		with TemporaryDirectory() as temp_dir:
			file_path = Path(temp_dir) / "config.json"
			file_path.write_text(
				'{"url": "https://example.com/", "timeout": 5}',
				encoding="utf-8",
			)

			result = load_config(file_path)

		self.assertEqual(
			result,
			{"url": "https://example.com/", "timeout": 5},
		)

	def test_rejects_non_object_json(self):
		with self.assertRaises(ValueError):
			validate_config(["https://example.com/", 5])

	def test_malformed_json_exits_with_code_1(self):
		with TemporaryDirectory() as temp_dir:
			file_path = Path(temp_dir) / "config.json"
			file_path.write_text("{invalid_json", encoding="utf-8")
			output = StringIO()

			with redirect_stdout(output):
				with self.assertRaises(SystemExit) as error:
					load_config(file_path)

		self.assertEqual(error.exception.code, 1)
		self.assertIn("некорректный JSON", output.getvalue())

	def test_miising_config_file_exits_with_code_1(self):
		with TemporaryDirectory() as temp_dir:
			missing_path = Path(temp_dir) / "missing.json"
			output = StringIO()

			with redirect_stdout(output):
				with self.assertRaises(SystemExit) as error:
					load_config(missing_path)

		self.assertEqual(error.exception.code, 1)
		self.assertIn("файл не найден", output.getvalue())


if __name__ == "__main__":
	unittest.main()
