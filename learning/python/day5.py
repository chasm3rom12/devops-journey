import json

from day4 import check_url


CONFIG_PATH = "learning/python/healthcheck.json"


def load_config(file_path):
	try:
		with open(file_path, encoding="utf-8") as file:
			return json.load(file)
	except FileNotFoundError:
		print(f"Ошибка: файл не найден: {file_path}")
		raise SystemExit(1)
	except json.JSONDecodeError as error:
		print(f"Ошибка: некорректный JSON: {error}")
		raise SystemExit(1)


def validate_config(config):
	if not isinstance(config, dict):
		raise ValueError("Корень JSON должен быть объектом")

	url = config.get("url")
	timeout = config.get("timeout")

	if not isinstance(url, str) or not url.startswith(("http://", "https://")):
		raise ValueError("Поле 'url' должно быть HTTP- или HTTPS-адресом")

	if type(timeout) is not int or timeout <= 0:
		raise ValueError("Поле 'timeout' должно быть положительным целым числом")

	return url, timeout


def main():
	config = load_config(CONFIG_PATH)

	try:
		url, timeout = validate_config(config)
	except ValueError as error:
		print(f"Ошибка конфигурации: {error}")
		raise SystemExit(1)

	status, error = check_url(url, timeout=timeout)

	if error is not None:
		print(f"Не удалось проверить сайт: {error}")
		raise SystemExit(1)

	print(f"HTTP-код: {status}")
	if 200 <= status <= 299:
		print("Сайт ответил успешно")
	else:
		print("Сайт ответил, но статус требует внимания")
		raise SystemExit(1)


if __name__ == "__main__":
	main()
