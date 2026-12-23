FROM python:3.12-slim
WORKDIR /app
COPY server.py README.md LICENSE ./
ENTRYPOINT ["python3", "server.py"]




