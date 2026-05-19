package com.healthcare;

import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.sqs.SqsClient;
import software.amazon.awssdk.services.sqs.model.*;
import java.net.URI;

public class ClaimConsumer {
    public static void main(String[] args) {
        String queueUrl = "http://localstack:4566/000000000000/claims-review-queue";

        SqsClient sqs = SqsClient.builder()
                .endpointOverride(URI.create("http://localstack:4566"))
                .region(Region.US_EAST_1)
                .build();

        System.out.println("Java Backend Consumer started. Polling queue...");

        while (true) {
            ReceiveMessageRequest receiveRequest = ReceiveMessageRequest.builder()
                    .queueUrl(queueUrl)
                    .maxNumberOfMessages(5)
                    .waitTimeSeconds(10)
                    .build();

            for (Message message : sqs.receiveMessage(receiveRequest).messages()) {
                System.out.println(" [JAVA ALERT] Processing High-Value Claim: " + message.body());
                
                // Delete after processing
                sqs.deleteMessage(DeleteMessageRequest.builder()
                        .queueUrl(queueUrl)
                        .receiptHandle(message.receiptHandle())
                        .build());
            }
        }
    }
}