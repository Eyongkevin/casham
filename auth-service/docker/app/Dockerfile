FROM alpine:latest AS compile-image

RUN apk add --no-cache \
    python3 \
    python3-dev \
    py3-pip \
    build-base \
    gcc \
    g++ \
    linux-headers \
    musl-dev \
    libffi-dev \
    postgresql-dev

RUN mkdir -p /opt/code
WORKDIR /opt/code

RUN python3 -m venv /opt/.venv

ENV PATH="/opt/.venv/bin:$PATH"

COPY pyproject.toml .

RUN pip install --upgrade pip setuptools wheel

RUN pip install \
    flask \
    flask-restx \
    flask-sqlalchemy \
    flask-migrate \
    sentry-sdk[flask] \
    gunicorn \
    psycopg[binary] \
    python-dotenv \
    pytest \
    pytest-cov

# ==================================================
# RUNTIME IMAGE
# ==================================================
FROM alpine:latest AS runtime-image

LABEL maintainer="Eyong Kevin Enowanyo <tonyparkerkenz@gmail.com>"
LABEL description="Flask auth service runtime (uWSGI)"

RUN apk add --update python3 curl && \
        rm -rf /var/cache/apk/*

RUN addgroup -S app && adduser -S app -G app

COPY --from=compile-image /opt/.venv /opt/.venv

ENV PATH="/opt/.venv/bin:$PATH"

COPY docker/app/start_server.sh /opt/start_server.sh
RUN chmod +x /opt/start_server.sh

COPY --chown=app:app src/ /opt/code/src
COPY --chown=app:app tests/ /opt/code/tests
COPY --chown=app:app wsgi.py /opt/code/

WORKDIR /opt/code

USER app

EXPOSE 5000

CMD ["/opt/start_server.sh"]
