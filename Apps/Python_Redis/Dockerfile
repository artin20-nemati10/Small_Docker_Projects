FROM docker.devneeds.ir/python:3.12-alpine

WORKDIR /app

COPY requirments.txt .

RUN pip install --no-cache-dir -r requirments.txt

COPY app.py .

RUN adduser -D appuser

USER appuser

EXPOSE 5000

CMD ["python","app.py"]

