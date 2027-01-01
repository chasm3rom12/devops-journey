import unittest
from urllib.error import HTTPError, URLError
from unittest.mock import MagicMock, patch

from day4 import check_url


class TestCheckUrl(unittest.TestCase):
	@patch("day4.urlopen")
	def test_successful_response(self, mock_urlopen):
		response = MagicMock()
		response.status = 200
		mock_urlopen.return_value.__enter__.return_value = response

		result = check_url("https://example.test")

		self.assertEqual(result, (200, None))
		mock_urlopen.assert_called_once_with(
			"https://example.test",
			timeout=5,
		)

	@patch("day4.urlopen")
	def test_http_error_returns_status_code(self, mock_urlopen):
		mock_urlopen.side_effect = HTTPError(
			"https://example.test",
			503,
			"Service Unavailable",
			None,
			None,
		)

		self.assertEqual(
			check_url("https://example.test"),
			(503, None),
		)

	@patch("day4.urlopen")
	def test_url_error_returns_reaason(self, mock_urlopen):
		mock_urlopen.side_effect = URLError("DNS lookup failed")

		self.assertEqual(
			check_url("https://example.test"),
			(None, "DNS lookup failed"),
		)

	def test_this_will_fail(self):
		self.assertEqual(1, 2)

if __name__ == "__main__":
	unittest.main()
