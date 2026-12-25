# syntax=docker/dockerfile:1
# Targets: "backend" (Reflex events) and "web" (Nginx serving the static frontend).

FROM node:22-slim AS node

FROM python:3.12-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

FROM base AS builder
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl unzip \
    && rm -rf /var/lib/apt/lists/*
COPY --from=node /usr/local/bin/node /usr/local/bin/node
ARG SITE_URL=http://localhost:8080
ARG CONTACT_EMAIL
ARG PROFILE_IMAGE
ARG CV_URL
ENV SITE_URL=${SITE_URL} REFLEX_API_URL=${SITE_URL}
COPY rxconfig.py ./
COPY reflex.lock ./reflex.lock
COPY portfolio ./portfolio
COPY assets ./assets
RUN reflex export --frontend-only --no-zip --env prod

FROM nginxinc/nginx-unprivileged:stable-alpine AS web
COPY deploy/nginx/web.conf /etc/nginx/conf.d/default.conf
COPY deploy/nginx/security-headers.conf /etc/nginx/security-headers.conf
COPY --from=builder /app/.web/build/client /usr/share/nginx/html

FROM base AS backend
RUN useradd --system --uid 10001 --home-dir /app app
COPY --chown=app:app rxconfig.py ./
COPY --chown=app:app portfolio ./portfolio
COPY --from=builder --chown=app:app /app/assets ./assets
RUN chown app:app /app
USER app
EXPOSE 8000
CMD ["reflex", "run", "--env", "prod", "--backend-only", "--backend-port", "8000"]
