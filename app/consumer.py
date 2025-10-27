import pika
import time
import sys

def main():
    connection = None
    # Loop para tentar conectar. O RabbitMQ pode demorar um pouco para iniciar.
    while not connection:
        try:
            connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
            print("Consumidor conectado ao RabbitMQ.")
        except pika.exceptions.AMQPConnectionError:
            print("Aguardando RabbitMQ... (tentando em 5s)")
            time.sleep(5)

    channel = connection.channel()
    channel.queue_declare(queue='minha_fila')

    # 1. Define a função que será chamada quando uma mensagem chegar
    def callback(ch, method, properties, body):
        # O 'body' vem em bytes, então decodificamos
        print(f" [x] MENSAGEM RECEBIDA: {body.decode()}")

    # 2. Diz ao RabbitMQ que a função 'callback' deve consumir da 'minha_fila'
    channel.basic_consume(queue='minha_fila',
                          auto_ack=True, # Confirmação automática (mais simples)
                          on_message_callback=callback)

    try:
        print(' [*] Aguardando mensagens. Pressione CTRL+C para sair.')
        # 3. Inicia o consumo (fica bloqueado aqui)
        channel.start_consuming()
    except KeyboardInterrupt:
        print("Consumidor encerrado.")
        connection.close()
        sys.exit(0)

if __name__ == '__main__':
    main()