import unittest

from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from day5 import load_config, main, validate_config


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

	def test_mising_config_file_exits_with_code_1(self):
		with TemporaryDirectory() as temp_dir:
			missing_path = Path(temp_dir) / "missing.json"
			output = StringIO()

			with redirect_stdout(output):
				with self.assertRaises(SystemExit) as error:
					load_config(missing_path)

		self.assertEqual(error.exception.code, 1)
		self.assertIn("файл не найден", output.getvalue())

	def test_main_prints_successful_http_status(self):
		config = {"url": "https://example.test/", "timeout": 5}
		output = StringIO()

		with patch("day5.load_config", return_value=config) as mock_load_config:
			with patch("day5.check_url", return_value=(200, None)) as mock_check_url:
				with redirect_stdout(output):
					result = main()

		self.assertIsNone(result)
		self.assertIn("HTTP-код: 200", output.getvalue())
		self.assertIn("Сайт ответил успешно", output.getvalue())
		mock_load_config.assert_called_once()
		mock_check_url.assert_called_once_with(
			"https://example.test/",
			timeout=5,
		)

	def test_main_reports_http_error_status(self):
		config = {"url": "https://example.test/", "timeout": 5}
		output = StringIO()

		with patch("day5.load_config", return_value=config):
			with patch("day5.check_url", return_value=(503, None)):
				with redirect_stdout(output):
					with self.assertRaises(SystemExit) as error:
						main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("HTTP-код: 503", output.getvalue())
		self.assertIn(
			"Сайт ответил, но статус требует внимания", 
			output.getvalue(),
		)

	def test_main_exits_when_url_check_fails(self):
		config = {"url": "https://example.test/", "timeout": 5}
		output = StringIO()

		with patch("day5.load_config", return_value=config):
			with patch("day5.check_url", return_value=(None, "timed out")):
				with redirect_stdout(output):
					with self.assertRaises(SystemExit) as error:
						main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("timed out", output.getvalue())
		self.assertNotIn("HTTP-код:", output.getvalue())

	def test_main_rejects_invalid_config_without_http_request(self):
		config = {"url": "https://example.test/", "timeout": 0}
		output = StringIO()

		with patch("day5.load_config", return_value=config):
			with patch("day5.check_url") as mock_check_url:
				with redirect_stdout(output):
					with self.assertRaises(SystemExit) as error:
						main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("Ошибка конфигурации", output.getvalue())
		mock_check_url.assert_not_called()



if __name__ == "__main__":
	unittest.main()
