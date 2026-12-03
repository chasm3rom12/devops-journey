import unittest

from day5 import validate_config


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


if __name__ == "__main__":
	unittest.main()
