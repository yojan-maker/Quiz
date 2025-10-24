# Imagen base con Python 3.10
FROM python:3.10-slim

# Instala dependencias del sistema necesarias para PyBullet y OpenGL
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    libglu1-mesa \
    libx11-6 \
    libxext6 \
    libxrender1 \
    libsm6 \
    && rm -rf /var/lib/apt/lists/*

# Crear carpeta de trabajo
WORKDIR /app

# Copiar archivos del proyecto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY pista.py .

# Configurar entorno gráfico
ENV DISPLAY=:0

# Comando por defecto
CMD ["python", "pista.py"]
