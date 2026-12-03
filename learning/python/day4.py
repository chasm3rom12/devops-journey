from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def check_url(url, timeout=5):
	try:
		with urlopen(url, timeout=timeout) as response:
			return response.status, None
	except HTTPError as error:
		# Сервер ответил, но код показывает ошибкуБ например 404 или 503.
		return error.code, None
	except URLError as error:
		# Не удалось подключиться: например, проблема DNS или соединения
		return None, str(error.reason)


def main():
	url = input("URL своего сайта: ").strip()
	status, error = check_url(url)

	if error is not None:
		print(f"Не удалось проверить сейт: {error}")
		raise SystemExit(1)

	print(f"HTTP-код: {status}")

	if 200<= status <= 299:
		print("Сайт ответил успешно")
	else:
		print("Сайт ответил, но статус требует внимания")


if __name__ == "__main__":
	main()
