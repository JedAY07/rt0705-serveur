FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask requests
RUN mkdir -p /app/templates /app/static
EXPOSE 5000
CMD ["python", "app.py"]