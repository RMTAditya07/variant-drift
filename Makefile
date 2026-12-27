.PHONY: up down psql schema run-sql

up:
	docker compose up -d --build

down:
	docker compose down

psql:
	docker compose exec db sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'

run-sql:
	@test -f "$(file)" || { echo "Usage: make run-sql file=sql/your_file.sql"; exit 1; }
	docker compose exec -T db sh -c 'psql -v ON_ERROR_STOP=1 -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"' < "$(file)"