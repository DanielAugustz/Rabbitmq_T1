from fastapi import FastAPI
from pydantic import BaseModel
import pika
import json

app = FastAPI()

# 1. Define o modelo da mensagem (o JSON que vamos receber)
class Message(BaseModel):
    nome: str
    texto: str

# 2. Cria o endpoint /enviar
@app.post("/enviar")
def enviar_mensagem(message: Message):
    try:
        # Conecta ao RabbitMQ (o nome 'rabbitmq' é o nome do serviço no docker-compose)
        connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
        channel = connection.channel()

        # Garante que a fila 'minha_fila' exista
        channel.queue_declare(queue='minha_fila')

        # Converte a mensagem Pydantic para uma string JSON
        message_body = message.model_dump_json()

        # Publica a mensagem na fila
        channel.basic_publish(exchange='',
                              routing_key='minha_fila',
                              body=message_body)
        
        connection.close()
        
        return {"status": "Mensagem enviada com sucesso!", "dados": message}

    except pika.exceptions.AMQPConnectionError:
        return {"status": "Erro", "detalhe": "Não foi possível conectar ao RabbitMQ."}