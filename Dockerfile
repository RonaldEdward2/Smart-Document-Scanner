# ==========================
# Base Image
# ==========================
FROM python:3.11-slim

# ==========================
# Working Directory
# ==========================
WORKDIR /app

# ==========================
# Install system packages
# ==========================
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# ==========================
# Copy requirements
# ==========================
COPY requirements.txt .

# ==========================
# Install Python packages
# ==========================
RUN pip install --no-cache-dir -r requirements.txt

# ==========================
# Copy source code
# ==========================
COPY . .

# ==========================
# Default command
# ==========================
ENTRYPOINT ["python", "app.py"]