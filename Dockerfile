FROM python:3.10-alpine

RUN apk update && apk add --no-cache openssl-dev bash

ARG PUID=1000
ARG PGID=1000
RUN addgroup -g $PGID appgroup && adduser -D -u $PUID -G appgroup appuser

WORKDIR /app

USER appuser

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

COPY .env /app/.env