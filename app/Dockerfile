# Usamos uma imagem base leve do Python
FROM python:3.10-slim

# Definimos o diretório de trabalho dentro do container
WORKDIR /code

# Copiamos o arquivo de dependências e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos o resto do código da aplicação
COPY . .

# O comando padrão (usado pelo 'producer') é iniciar o servidor FastAPI
CMD ["uvicorn", "producer:app", "--host", "0.0.0.0", "--port", "80"]