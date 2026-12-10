import unittest

from unittest.mock import patch
from argparse import ArgumentTypeError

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




if __name__ == "__main__":
	unittest.main()
