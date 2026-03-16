from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis import Redis
import os

app = FastAPI()

# DODAJ OVO: Dozvoli frontendu da pristupi API-ju
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Host 'db' odgovara imenu servisa u compose.yaml
redis = Redis(host=os.getenv('REDIS_HOST', 'db'), port=6379, decode_responses=True)

@app.get("/api")
def get_stats():
    count = redis.incr('hits')
    return {"counter": count, "message": "Pozdrav sa FastAPI-ja!"}