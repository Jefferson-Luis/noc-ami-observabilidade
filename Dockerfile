FROM python:3.9-slim
WORKDIR /app
COPY health_check.py .
RUN pip install requests
CMD ["python", "health_check.py"]