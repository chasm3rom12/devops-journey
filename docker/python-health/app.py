from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging
import os

import psycopg



SERVICE_NAME = os.getenv("SERVICE_NAME", "python-health")



def connect_db():
	return psycopg.connect(
		host=os.getenv("DB_HOST", "db"),
		port=int(os.getenv("DB_PORT", "5432")),
		dbname=os.environ["POSTGRES_DB"],
		user=os.environ["POSTGRES_USER"],
		password=os.environ["POSTGRES_PASSWORD"],
		connect_timeout=2,
	)


def init_db():
	with connect_db() as connection:
		with connection.cursor() as cursor:
			cursor.execute(
				"""
				CREATE TABLE IF NOT EXISTS visit_counter (
					id integer PRIMARY KEY,
					visits integer NOT NULL
				)
				"""
			)
			cursor.execute(
				"""
				INSERT INTO visit_counter (id, visits)
				VALUES (1, 0)
				ON CONFLICT (id) DO NOTHING
				"""
			)


def increment_visits():
	with connect_db() as connection:
		with connection.cursor() as cursor:
			cursor.execute(
				"""
				UPDATE visit_counter
				SET visits = visits + 1
				WHERE id = 1
				RETURNING visits
				"""
			)
			return cursor.fetchone()[0]

def database_is_ready():
	try:
		with connect_db() as connection:
			with connection.cursor() as cursor:
				cursor.execute("SELECT 1")
		return True
	except psycopg.Error:
		logging.exception("Проверка готовности БД не прошла")
		return False


class HealthHandler(BaseHTTPRequestHandler):
	def send_json(self, status_code, response):
		body = json.dumps(response).encode("utf-8")

		self.send_response(status_code)
		self.send_header("Content-Type", "application/json")
		self.send_header("Content-Length", str(len(body)))
		self.end_headers()
		self.wfile.write(body)


	def do_GET(self):
		if self.path == "/health":
			self.send_json(
				200,
				{"status": "ok", "service": SERVICE_NAME},
			)
			return

		if self.path == "/ready":
			if database_is_ready():
				self.send_json(
					200,
					{"status": "ready", "service": SERVICE_NAME},
				)
			else:
				self.send_json(
					503,
					{"status": "not ready", "service": SERVICE_NAME},
				)
			return

		if self.path == "/visits":
			try:
				visits = increment_visits()
			except psycopg.Error:
				logging.exception("Не удалось обратиться к PostgreSQL")
				self.send_json(503, {"error": "database unavailable"})
				return

			self.send_json(
				200,
				{"service": SERVICE_NAME, "visits": visits},
			)
			return

		self.send_json(404, {"error": "not found"})

logging.basicConfig(level=logging.INFO)
init_db()

server = HTTPServer(("0.0.0.0", 8000), HealthHandler)
print(f"Сервис {SERVICE_NAME} слушает порт 8000", flush=True)
server.serve_forever()
