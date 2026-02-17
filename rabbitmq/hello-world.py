import pika

params = pika.URLParameters('amqp://leeb:monkey@10.0.3.9:5672/1')
connection = pika.BlockingConnection(params)
channel = connection.channel()
