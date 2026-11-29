service_name = input("Имя сервиса: ")

running_answer = input("Сервис работает? (да\нет): ").strip().lower()
is_running = running_answer == "да"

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
print(f"Тип HTTP-кода: {type(http_status).__name__}")

if is_running and http_status == 200:
	print("Проверка пройдена")
else:
	print("Нужно проверить сервис")
