def percentage(part, total):
	if total == 0:
		return 0
	return part / total * 100

status_codes = [200, 404, 500, 503, 200, 502, 302]
#status_codes = []
#status_codes.append(200)

client_errors = 0
server_errors = 0
successful = 0
redirects = 0

for status in status_codes:
	if 200 <= status <= 299:
		successful += 1
	elif 300 <= status <= 399:
		redirects += 1
	elif 400 <= status <= 499:
		client_errors += 1
	elif 500 <= status <= 599:
		server_errors += 1

server_error_percent = percentage(server_errors, len(status_codes))
print(f"Доля ошибок сервера: {server_error_percent:.1f}%")
print(f"Всего ответов: {len(status_codes)}")
print(f"Успешно (2xx): {successful}")
print(f"Перенаправления (3xx): {redirects}")
print(f"Ошибок клиента (4xx): {client_errors}")
print(f"Ошибок сервера (5xx): {server_errors}")
