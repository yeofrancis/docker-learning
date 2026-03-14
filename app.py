from flask import Flask
import os
import redis

app = Flask(__name__)

app_name = os.getenv('APP_NAME', 'My Flask App')

redis_client = redis.Redis(
    host='redis', 
    port=6379, 
    decode_responses=True)


@app.route('/')
def hello():
    count = redis_client.incr('visits')
    return f"Hello from {app_name}! Visits: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

