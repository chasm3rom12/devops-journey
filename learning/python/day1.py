service_name = "nginx"
is_running = False
http_status = 200

print(type(service_name).__name__)
print(type(is_running).__name__)
print(type(http_status).__name__)

print(f"Сервис: {service_name}")
print(f"Работает: {is_running}")
print(f"HTTP-код: {http_status}")

if is_running and http_status == 200:
	print("Проверка пройдена")
else:
	print("Нужно проверить сервис")
