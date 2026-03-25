import json
import uuid

from confluent_kafka import Producer

producer_config = {"bootstrap.servers": "localhost:9092"}

producer = Producer(producer_config)

order = {
    "order_id": str(uuid.uuid4()),
    "user": "Nayeem",
    "item": "pen",
    "quantity": 2,
    "price": 100,
    "status": "PENDING",
}

value = json.dumps(order).encode("utf-8")


def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered {msg.value().decode('utf-8')}")
        print("delivered to topic: ", msg.topic())
        print("delivered to partition: ", msg.partition())
        print("delivered to offset: ", msg.offset())


producer.produce(topic="orders", value=value, callback=delivery_report)

producer.flush()
