provider "aws" {
 region = "ap-southeast-2"
}

resource "aws_sqs_queue" "monitor_queue" {
 name = "ai-monitor-queue"
}

resource "aws_cloudwatch_log_group" "agents" {
 name = "/ai-agents"
}