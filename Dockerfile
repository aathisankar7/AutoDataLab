FROM python:3.11-slim

WORKDIR /app

RUN pip install pandas matplotlib

COPY runner.py .

CMD ["python", "runner.py"]