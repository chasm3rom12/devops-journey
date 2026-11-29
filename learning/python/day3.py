def load_status_codes(file_path):
	status_codes = []

	try:
		with open(file_path, encoding="utf-8") as file:
			for line_number, line in enumerate(file, start=1):
				line = line.strip()
		
				if not line:
					continue

				try:
					status = int(line)
				except ValueError:
					print(f"Строка {line_number}: пропускаю нечиcловое значение")
					continue
		
				if 100 <= status <= 599:
					status_codes.append(status)
				else:
					print(f"Строка {line_number}: код вне диапазона 100-599")

	except FileNotFoundError:
		print(f"Ошибка: файл не найден: {file_path}")
		raise SystemExit(1)

	return status_codes

def count_statistics(status_codes):
	informational = 0
	successful = 0
	redirects = 0
	client_errors = 0
	server_errors = 0

	for status in status_codes:
		if 100 <= status <= 199:
			informational += 1
		elif 200 <= status <= 299:
			successful += 1
		elif 300 <= status <= 399:
			redirects += 1
		elif 400 <= status <= 499:
			client_errors += 1
		elif 500 <= status <= 599:
			server_errors += 1

	return informational, successful, redirects, client_errors, server_errors


def percentage(part, total):
	if total == 0:
		return 0
	return part / total * 100

def main():
	file_path = "learning/python/status_codes.txt"
	status_codes = load_status_codes(file_path)

	informational, successful, redirects, client_errors, server_errors = (
		count_statistics(status_codes)
	)
	server_error_percent = percentage(server_errors, len(status_codes))

	print(f"Доля ошибок сервера: {server_error_percent:.1f}%")
	print(f"Всего ответов: {len(status_codes)}")
	print(f"Информационные ответы (1xx): {informational}")
	print(f"Успешно (2xx): {successful}")
	print(f"Перенаправления (3xx): {redirects}")
	print(f"Ошибок клиента (4xx): {client_errors}")
	print(f"Ошибок сервера (5xx): {server_errors}")



if __name__ == "__main__":
	main()
