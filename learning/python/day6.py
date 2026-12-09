import logging

from day4 import check_url
from day5 import CONFIG_PATH, load_config, validate_config

logger = logging.getLogger(__name__)



def main():
	logging.basicConfig(
		level=logging.INFO,
		format="%(asctime)s %(levelname)s %(message)s",
	)

	config = load_config(CONFIG_PATH)

	try:
		url, timeout = validate_config(config)
	except ValueError as error:
		logger.error("Ошибка конфигурации: %s", error)
		raise SystemExit(1)

	status, error = check_url(url, timeout=timeout)

	if error is not None:
		logger.error("Не удалось проверить сайт: %s", error)
		raise SystemExit(1)

	if 200 <= status <= 299:
		logger.info("HTTP-код: %s; сайт ответил успешно", status)
		return

	logger.error("HTTP-код: %s; статус требует внимания", status)
	raise SystemExit(1)


if __name__ == "__main__":
	main()
