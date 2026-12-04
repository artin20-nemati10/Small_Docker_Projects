FROM docker.devneeds.ir/python:3.13-slim

WORKDIR /app

COPY requirments.txt .

RUN pip install --no-cache-dir -r requirments.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]

