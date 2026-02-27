import pika
import sys
import os


def main():
    # Connect to RabbitMQ
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()

    # Declare queue
    channel.queue_declare(queue="lease_tasks")

    # Define message task
    def callback(ch, method, properties, body):
        print(f" [Python Worker] Received: {body.decode()}")
        print(" [Python Worker] Ready to trigger extraction...")

    # Start consuming
    channel.basic_consume(
        queue="lease_tasks", on_message_callback=callback, auto_ack=True
    )

    print(" [*] Waiting for messages. To exit press CTRL + C")
    channel.start_consuming()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)
