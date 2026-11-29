service_name = input("Имя сервиса: ")

running_answer = input("Сервис работает? (да\нет): ").strip().lower()
is_running = running_answer == "да"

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

while True:
	try:
		http_status = int(input("HTTP-код "))
	except ValueError:
		print("Ошибка: введите целое число")
		continue

	if 100 <= http_status <= 599:
		break

	print("Ошибка: HTTP-код должен быть от 100 до 599")

print(f"Сервис: {service_name}")
print(f"Работает: {is_running}")
print(f"HTTP-код: {http_status}")
print(f"Категория ответа: {get_status_category(http_status)}")
print(f"Тип HTTP-кода: {type(http_status).__name__}")

def get_health_message(is_running, http_status):
	if is_running and http_status == 200:
		return "Проверка пройдена"
	return "Нужно проверить сервис"

message = get_health_message(is_running, http_status)
print(message)
