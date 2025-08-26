from confluent_kafka import Consumer
from pymongo import MongoClient
import json, time

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'my_group',
    'auto.offset.reset': 'earliest'
})

consumer.subscribe(["interesting"])

client = MongoClient("mongodb://localhost:27017/")
db = client["news_db"]
collection = db["interesting"]

while True:
    msg = consumer.poll(1.0)
    if msg is None or msg.error():
        continue
    data = json.loads(msg.value().decode('utf-8'))
    data["timestamp"] = time.time()
    collection.insert_one(data)
    print(data)
