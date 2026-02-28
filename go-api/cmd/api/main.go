package main

import (
	"context"
	"log"
	"time"

	// Generated proto codes
	pb "extractor/go-api/internal/pb"

	amqp "github.com/rabbitmq/amqp091-go"
	"google.golang.org/protobuf/proto"
)

func main() {
	conn, err := amqp.Dial("amqp://guest:guest@localhost:5672/")
	if err != nil {
		log.Fatalf("Failed to connect: %v", err)
	}
	defer conn.Close()

	ch, err := conn.Channel()
	if err != nil {
		log.Fatalf("Failed to open channel: %v", err)
	}
	defer ch.Close()

	q, _ := ch.QueueDeclare("lease_tasks", false, false, false, false, nil)

	task := &pb.ExtractionTask{
		TaskId:     "task_999",
		FilePaths:  []string{"/data/Arkansas-Jessica Martin(Different Tenant Names and Monthly Rents).pdf", "/data/Ohio-Ava Richardson  (Different Names, dates, rent and late fee).pdf"},
		BucketName: "lenderiq-smart-inbox",
	}

	body, err := proto.Marshal(task)
	if err != nil {
		log.Fatalf("Failed to encode task: %v", err)
	}

	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()

	err = ch.PublishWithContext(
		ctx,
		"",
		q.Name,
		false,
		false,
		amqp.Publishing{
			ContentType: "application/x-protobuf",
			Body:        body,
		},
	)
	log.Printf(" [x] Sent Protobuf task: %s", task.TaskId)
}
