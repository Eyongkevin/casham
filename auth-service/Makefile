dev-start:
	uv run gunicorn \
		--bind 0.0.0.0:5000 \
		--workers 2 \
		--threads 4 \
		--timeout 120 \
		wsgi:app

flask-shell:
	export FLASK_APP=wsgi:app && \
	uv run flask shell

routes:
	export FLASK_APP=wsgi:app && \
	uv run flask routes

db-init:
	export FLASK_APP=wsgi:app && \
	uv run flask db init

# make db-migrate m="create user table"
db-migrate:
	export FLASK_APP=wsgi:app && \
	uv run flask db migrate -m "$(m)"

db-upgrade:
	export FLASK_APP=wsgi:app && \
	uv run flask db upgrade

test:
	export FLASK_APP=wsgi:app && \
	uv run pytest 