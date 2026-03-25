# Kafka Practice

A hands-on project for learning Apache Kafka with Python using the `confluent-kafka` client library. Includes a producer that sends order events and a consumer that processes them in real time.

## Architecture

```
┌────────────┐      orders topic      ┌──────────────────┐
│  Producer   │ ───────────────────▶  │ Tracker Consumer  │
│ (producer.py)│                      │(tracker_consumer.py)│
└────────────┘                        └──────────────────┘
                    ▲
                    │
            ┌───────┴────────┐
            │  Kafka Broker  │
            │  (Docker/KRaft)│
            └────────────────┘
```

## Prerequisites

- **Python 3.10+**
- **Docker & Docker Compose**

## Setup

### 1. Start Kafka

```bash
docker-compose up -d
```

This spins up a single-node Kafka broker using **KRaft** mode (no Zookeeper required) on `localhost:9092`.

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install confluent-kafka
```

## Usage

### Produce an order event

```bash
python producer.py
```

Sends a JSON-serialized order message to the `orders` topic and prints delivery confirmation including topic, partition, and offset.

### Consume order events

```bash
python tracker_consumer.py
```

Subscribes to the `orders` topic (consumer group: `tracker-group`) and prints received orders in real time. Press `Ctrl+C` to stop.

## Project Structure

```
.
├── docker-compose.yaml    # Kafka broker (KRaft mode)
├── producer.py            # Produces order events to the "orders" topic
├── tracker_consumer.py    # Consumes and displays order events
├── main.py                # Additional entry point / experiments
├── requirements.txt       # (optional) Pin your dependencies here
└── README.md
```

## Key Concepts Covered

- **KRaft mode** — Running Kafka without Zookeeper
- **Producer** — Serializing and sending JSON messages with delivery callbacks
- **Consumer** — Subscribing to topics, polling messages, and deserializing JSON
- **Consumer groups** — Offset management with `auto.offset.reset`
