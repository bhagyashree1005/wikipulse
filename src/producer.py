import json
import requests
from kafka import KafkaProducer

STREAM_URL = "https://stream.wikimedia.org/v2/stream/recentchange"
TOPIC = "wikipedia-edits"

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

def main():
    print("Listening to Wikipedia edits...")
    with requests.get(STREAM_URL, stream=True, headers={"User-Agent": "WikiPulse/1.0"}) as response:
        for line in response.iter_lines():
            if line and line.startswith(b"data:"):
                event = json.loads(line[5:])
                if event.get("type") == "edit":
                    producer.send(TOPIC, event)
                    print(event.get("wiki"), event.get("title"), event.get("user"))

if __name__ == "__main__":
    main()
