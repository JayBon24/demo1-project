FROM python:3.9-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first for better layer caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Default entry; override with CMD args if needed
ENTRYPOINT ["python", "cli.py"]
CMD ["--task", "init", "--config", "config.example.yml"]
