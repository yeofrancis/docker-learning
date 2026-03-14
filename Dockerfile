FROM python:3.10-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 5000

ENV APP_NAME="Dockerized Flask"

CMD ["python", "app.py"]