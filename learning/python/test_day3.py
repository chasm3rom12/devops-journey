import unittest

from day3 import count_statistics, percentage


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


if __name__ == "__main__":
	unittest.main()
