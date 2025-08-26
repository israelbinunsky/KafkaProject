from confluent_kafka import Producer
import json

producer = Producer({'bootstrap.servers': 'localhost:9092'})

def publish(topic, message):
    producer.produce(topic, json.dumps(message).encode('utf-8'))
    producer.flush()