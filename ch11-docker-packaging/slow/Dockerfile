FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
RUN mkdir /data
ENV MEMO_FILE=/data/memo.json
ENTRYPOINT ["python", "src/memo.py"]
