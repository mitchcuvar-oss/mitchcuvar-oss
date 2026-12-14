# Reconstructed example for the upstream Python status service.
FROM python:3.12-slim
WORKDIR /app
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin app
COPY --chown=app:app app.py /app/app.py
USER app
EXPOSE 8080
CMD ["python", "/app/app.py"]
