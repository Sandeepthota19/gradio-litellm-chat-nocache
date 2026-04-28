# ================================
# Base Image
# ================================
FROM python:3.11-slim

# ================================
# Set Working Directory
# ================================
WORKDIR /app

# ================================
# Install Dependencies
# ================================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ================================
# Copy Application Files
# ================================
COPY app.py .
COPY config.yaml .

# ================================
# Expose Ports
# ================================
# Gradio UI
EXPOSE 7860
# LiteLLM Proxy
EXPOSE 4000

# ================================
# Default Command
# ================================
CMD ["python", "app.py"]
