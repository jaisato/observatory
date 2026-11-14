export PYTHONPATH := src

ENV_FILE ?= .env
COMPOSE_FILES = -f compose.yaml -f compose.langfuse.yaml -f compose.prod.yaml -f compose.phoenix.yaml
COMPOSE = docker compose --env-file $(ENV_FILE)

.PHONY: env up down test config eval redteam report smoke

env:
	./scripts/ensure-env.sh

up: env
	$(COMPOSE) -f compose.yaml up -d

up-langfuse: env
	$(COMPOSE) $(COMPOSE_FILES) --profile langfuse up -d

down:
	-$(COMPOSE) --env-file .env.example $(COMPOSE_FILES) --profile langfuse --profile phoenix --profile prod down --remove-orphans

test:
	python -m pytest

config:
	docker compose --env-file .env.example $(COMPOSE_FILES) --profile langfuse --profile phoenix --profile prod config >/dev/null

eval:
	python -m observatory.eval_runner --write reports/latest.json

redteam:
	python -m observatory.redteam --write reports/latest.json

report:
	python -m observatory.report

smoke: env
	$(COMPOSE) -f compose.yaml up -d otel-collector
	python -m observatory.smoke
	$(COMPOSE) -f compose.yaml stop otel-collector
