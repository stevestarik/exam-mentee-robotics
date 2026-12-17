FROM python:3.12-alpine

ARG APP_VERSION=0.0.0

LABEL org.opencontainers.image.version="${APP_VERSION}"

ENV APP_VERSION="${APP_VERSION}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN adduser -D appuser
COPY --chown=appuser:appuser hello_world.py .

USER appuser

CMD ["python", "hello_world.py"]
