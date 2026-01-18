FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (Postgres driver)
RUN apt-get update \
 && apt-get install -y build-essential libpq-dev \
 && rm -rf /var/lib/apt/lists/*

# Install pip tools
RUN pip install --upgrade pip setuptools wheel

# Copy dependency definition first (better caching)
COPY pyproject.toml .

# Install dependencies from pyproject.toml
RUN pip install .

# Copy app source
COPY app ./app

EXPOSE 5000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000", "--reload"]
