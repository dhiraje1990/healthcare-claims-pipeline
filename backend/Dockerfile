FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install boto3 pytest behave
CMD ["python", "main.py"]