import pika
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import lease_pb2 as lease_pb2


def callback(ch, method, properties, body):
    task = lease_pb2.ExtractionTask()
    task.ParseFromString(body)
    print(f" [Python Worker] Received Task ID: {task.task_id}")
    print(f" [Python Worker] Files to process: {list(task.file_paths)}")
    print(f" [Python Worker] Target Bucket: {task.bucket_name}")

    print(" --- Ready for GCS Upload --- ")


def main():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()
    channel.queue_declare(queue="lease_tasks")

    channel.basic_consume(
        queue="lease_tasks", on_message_callback=callback, auto_ack=True
    )

    print(" [*] Worker Online. Waiting for Protobuf tasks...")
    channel.start_consuming()


if __name__ == "__main__":
    main()
