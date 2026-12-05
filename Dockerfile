FROM python:3.13-slim

WORKDIR /app

# Dependencias del sistema para que Reflex compile el frontend
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    unzip \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

# Copiar binario de uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Instalar dependencias de Python con uv
COPY pyproject.toml uv.lock* ./
RUN uv sync --frozen --no-dev

# Copiar código fuente de la aplicación
COPY . .

# Exportar frontend estático durante el build para servirlo más rápido en producción
RUN uv run reflex export --frontend-only --no-zip

ENV PORT=8000
CMD ["sh", "-c", "uv run reflex run --env prod --backend-host 0.0.0.0 --frontend-host 0.0.0.0 --frontend-port $PORT"]