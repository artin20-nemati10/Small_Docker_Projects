import os
import redis
from flask import Flask

app = Flask(__name__)

r = redis.Redis(host=os.environ.get("REDIS_HOST","redis"), port=6379, decode_responses=True)

@app.route("/")
def index():
    count = r.incr("hits")
    return f"CHeck Counts {count}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
