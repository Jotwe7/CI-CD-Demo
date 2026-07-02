# Einfaches Docker-Image für die Deploy-Stufe der Pipeline
FROM python:3.12-slim

WORKDIR /app

COPY src/ ./src/

CMD ["python", "src/calculator.py"]
