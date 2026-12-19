FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt ./
RUN --mount=type=secret,id=pip_ca \
    if [ -f /run/secrets/pip_ca ]; then export PIP_CERT=/run/secrets/pip_ca; fi; \
    pip install --no-cache-dir --only-binary=:all: -r requirements.txt
COPY --chown=10001:10001 shekel ./shekel
RUN groupadd --gid 10001 shekel \
    && useradd --uid 10001 --gid shekel --no-create-home shekel \
    && install -d -m 0700 -o 10001 -g 10001 /data /backups
USER 10001:10001
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--no-control-socket", "--umask", "0o077", "--workers", "1", "--threads", "3", "--timeout", "100", "shekel:create_app()"]
