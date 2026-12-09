import unittest

from unittest.mock import patch

from day6 import main


class TestHealthcheckLogging(unittest.TestCase):
	def test_success_logs_info_and_returns_normally(self):
		config = {"url": "https://example.test/", "timeout": 5}

		with patch("day6.load_config", return_value=config):
			with patch("day6.check_url", return_value=(200, None)):
				with self.assertLogs("day6", level="INFO") as logs:
					result = main()

		self.assertIsNone(result)
		self.assertIn("INFO", logs.output[0])
		self.assertIn("HTTP-код: 200", logs.output[0])

	def test_http_error_logs_error_and_exits_with_1(self):
		config = {"url": "https://example.test/", "timeout": 5}

		with patch("day6.load_config", return_value=config):
			with patch("day6.check_url", return_value=(503, None)):
				with self.assertLogs("day6", level="ERROR") as logs:
					with self.assertRaises(SystemExit) as error:
						main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("ERROR", logs.output[0])
		self.assertIn("HTTP-код: 503", logs.output[0])


	def test_connection_error_logs_error_and_exits_with_1(self):
		config = {"url": "https://example.test/", "timeout": 5}

		with patch("day6.load_config", return_value=config):
			with patch("day6.check_url", return_value=(None, "timed out")):
				with self.assertLogs("day6", level="ERROR") as logs:
					with self.assertRaises(SystemExit) as error:
						main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("ERROR", logs.output[0])
		self.assertIn("timed out", logs.output[0])


	def test_invalid_config_logs_error_without_http_request(self):
		config = {"url": "https://example.test/", "timeout": 0}

		with patch("day6.load_config", return_value=config):
			with patch(
				"day6.validate_config", 
				side_effect=ValueError("неверный таймаут"),
			):
				with patch("day6.check_url") as mock_check_url:
					with self.assertLogs("day6", level="ERROR") as logs:
						with self.assertRaises(SystemExit) as error:
							main()

		self.assertEqual(error.exception.code, 1)
		self.assertIn("Ошибка конфигурации", logs.output[0])
		mock_check_url.assert_not_called()



if __name__ == "__main__":
	unittest.main()
