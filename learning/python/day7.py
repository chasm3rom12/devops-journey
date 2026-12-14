import argparse
import logging

from day4 import check_url
from day5 import CONFIG_PATH, load_config, validate_config



logger = logging.getLogger(__name__)


def positive_int(value):
	try:
		number = int(value)
	except ValueError:
		raise argparse.ArgumentTypeError("нужно указать целое число")

	if number <= 0:
		raise argparse.ArgumentTypeError("число должно быть больше нуля")

	return number

def parse_args(argv=None):
	parser = argparse.ArgumentParser(
		description="Проверить сайт по настройкам из JSON-файла"
	)
	parser.add_argument(
		"--config",
		default=CONFIG_PATH,
		help=f"путь к JSON-конфигу (по умолчанию: {CONFIG_PATH})",
	)
	parser.add_argument(
		"--timeout",
		type=positive_int,
		default=None,
		help="таймаут HTTP-запроса в секундах (по умолчанию: значение из конфига)",
	)
	parser.add_argument(
		"--log-level",
		choices=("DEBUG", "INFO", "WARNING", "ERROR"),
		default="INFO",
		help="уровень журналирования (по умолчанию: INFO)",
	)
	return parser.parse_args(argv)



def main(argv=None):
	args = parse_args(argv)

	logging.basicConfig(
		level=getattr(logging, args.log_level),
		format="%(asctime)s %(levelname)s %(message)s",
	)

	config = load_config(CONFIG_PATH)
	if args.timeout is not None:
		config["timeout"] = args.timeout

	try:
		url, timeout = validate_config(config)
	except ValueError as error:
		logger.error("Ошибка конфигурации: %s", error)
		raise SystemExit(1)

	logger.debug("Начинаю HTTP-проверку; таймаут: %s сек.", timeout)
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
