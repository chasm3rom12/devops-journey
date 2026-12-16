import unittest
import subprocess
import sys

from unittest.mock import patch
from argparse import ArgumentTypeError
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from day7 import CONFIG_PATH, main, parse_args, positive_int



class TestParseArgs(unittest.TestCase):
	def test_default_config_path(self):
		args = parse_args([])

		self.assertEqual(args.config, CONFIG_PATH)

	def test_custom_config_path(self):
		args = parse_args(["--config", "custom.json"])

		self.assertEqual(args.config, "custom.json")

	def test_timeout_is_none_when_not_provided(self):
		args = parse_args([])

		self.assertIsNone(args.timeout)

	def test_custom_timeout_is_parsed_as_integer(self):
		args = parse_args(["--timeout", "10"])

		self.assertEqual(args.timeout, 10)
		self.assertIs(type(args.timeout), int)

	def test_main_passes_timeout_override_to_check_url(self):
		config = {"url": "https://example.test/", "timeout": 5}

		with patch("day7.load_config", return_value=config):
			with patch("day7.check_url", return_value=(200, None)) as mock_check_url:
				main(["--timeout", "10"])

		mock_check_url.assert_called_once_with(
			"https://example.test/",
			timeout=10,
		)

	def test_positive_int_accepts_positive_number(self):
		result = positive_int("10")


		self.assertEqual(result, 10)
		self.assertIs(type(result), int)

	def test_positive_int_rejects_zero(self):
		with self.assertRaises(ArgumentTypeError):
			positive_int("0")


	def test_positive_int_rejects_negative_number(self):
		with self.assertRaises(ArgumentTypeError):
			positive_int("-3")


	def test_positive_int_rejects_text(self):
		with self.assertRaises(ArgumentTypeError):
			positive_int("abc")

	def test_parse_args_rejects_zero_timeout(self):
		error_output = StringIO()

		with redirect_stderr(error_output):
			with self.assertRaises(SystemExit) as error:
				parse_args(["--timeout", "0"])

		self.assertEqual(error.exception.code, 2)
		self.assertIn(
			"число должно быть больше нуля",
			error_output.getvalue(),
		)

	def test_parse_args_rejects_text_timeout(self):
		error_output = StringIO()

		with redirect_stderr(error_output):
			with self.assertRaises(SystemExit) as error:
				parse_args(["--timeout", "abc"])

		self.assertEqual(error.exception.code, 2)
		self.assertIn("нужно указать целое число", error_output.getvalue())

	def test_default_log_level_is_info(self):
		args = parse_args([])

		self.assertEqual(args.log_level, "INFO")


	def test_debug_log_level_is_accepted(self):
		args = parse_args(["--log-level", "DEBUG"])

		self.assertEqual(args.log_level, "DEBUG")


	def test_unknown_log_level_is_rejected(self):
		error_output = StringIO()

		with redirect_stderr(error_output):
			with self.assertRaises(SystemExit) as error:
				parse_args(["--log-level", "TRACE"])

		self.assertEqual(error.exception.code, 2)
		self.assertIn("TRACE", error_output.getvalue())

	def test_main_debug_level_emits_debug_messages(self):
		config = {"url": "https://example.test/", "timeout": 5}

		with patch("day7.load_config", return_value=config):
			with patch("day7.check_url", return_value=(200, None)):
				with self.assertLogs("day7", level="DEBUG") as logs:
					main(["--log-level", "DEBUG"])

		self.assertTrue(
			any("DEBUG" in message and "Начинаю HTTP-проверку" in message
				for message in logs.output)
		)


class TestCliProcess(unittest.TestCase):
	def test_help_exits_successfully(self):
		script_path = Path(__file__).with_name("day7.py")

		result = subprocess.run(
			[sys.executable, str(script_path), "--help"],
			capture_output=True,
			text=True,
			timeout=10,
		)

		self.assertEqual(result.returncode, 0)
		self.assertIn("--config", result.stdout)
		self.assertIn("--timeout", result.stdout)
		self.assertIn("--log-level", result.stdout)

	def test_invalid_timeout_exits_with_code_2(self):
		script_path = Path(__file__).with_name("day7.py")

		result = subprocess.run(
			[sys.executable, str(script_path), "--timeout", "0"],
			capture_output=True,
			text=True,
			timeout=10,
		)

		self.assertEqual(result.returncode, 2)
		self.assertIn(
			"число должно быть больше нуля",
			result.stderr,
		)

	def test_missing_config__exits_with_code_1(self):
		script_path = Path(__file__).with_name("day7.py")

		with TemporaryDirectory() as temp_dir:
			missing_config = Path(temp_dir) / "missing.json"

			result = subprocess.run(
				[
					sys.executable, 
					str(script_path), 
					"--config", 
					str(missing_config),
				],
				capture_output=True,
				text=True,
				timeout=10,
			)

		self.assertEqual(result.returncode, 1)
		self.assertIn("файл не найден",	result.stdout)




if __name__ == "__main__":
	unittest.main()
