def get_status_category(status):
	if 100 <= status <= 199:
		return "Информационный ответ (1xx)"
	if 200 <= status <= 299:
		return "Успех (2xx)"
	elif 300 <= status <= 399:
		return "Перенаправление (3xx)"
	elif 400 <= status <= 499:
		return "Ошибка запроса (4xx)"
	else:
		return "Ошибка сервера (5xx)"

status_codes = range(400, 410, -2)

for status in status_codes:
	category = get_status_category(status)
	print(f"{status}: {category}")
