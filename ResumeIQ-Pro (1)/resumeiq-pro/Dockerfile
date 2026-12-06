FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Optional semantic matching (large). Uncomment to enable SBERT:
# COPY requirements-optional.txt .
# RUN pip install --no-cache-dir -r requirements-optional.txt

COPY . .
RUN useradd -m appuser && chown -R appuser /app
USER appuser

ENV PORT=5000 USE_SBERT=0
EXPOSE 5000
CMD ["sh", "-c", "gunicorn app:app --workers 2 --timeout 120 --bind 0.0.0.0:${PORT}"]
