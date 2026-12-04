FROM docker.devneeds.ir/python:3.13-slim

WORKDIR /app

COPY app/requirments.txt .

RUN pip install --no-cache-dir -r requirments.txt

COPY app/ .

EXPOSE 5000

CMD ["python", "app.py"]

