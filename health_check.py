import redis

def check_redis():
    try:
        r = redis.Redis(host='localhost', port=6379, db=0)
        r.ping()
        print("✅ Redis is healthy")
    except redis.ConnectionError:
        print("❌ Redis is down. Please start Redis server.")

if __name__ == "__main__":
    check_redis()
