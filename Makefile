.DEFAULT_GOAL := help

up:
	docker compose up --build -d

down:
	docker compose down

ps:
	docker compose ps

run-order:
	cd order_service && poetry run uvicorn src.app.main:app --host 127.0.0.1 --port 8002

run-product:
	cd product_service && poetry run uvicorn src.app.main:app --host 127.0.0.1 --port 8001

run-discount:
	cd discount_service && poetry run uvicorn src.app.main:app --host 127.0.0.1 --port 8003

help:
	@echo "Available commands:"
	@echo "  make up           - Build and start all services in Docker"
	@echo "  make down         - Stop and remove all containers"
	@echo "  make ps           - Show status of running containers"
	@echo "  make run-order    - Run Order Service locally (Poetry required)"
	@echo "  make run-product  - Run Product Service locally (Poetry required)"
	@echo "  make run-discount - Run Discount Service locally (Poetry required)"
