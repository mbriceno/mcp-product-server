FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

FROM python:3.11-slim

WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .

ENV PATH=/root/.local/bin:$PATH
EXPOSE 8000

COPY docker/start.sh /app/start.sh
RUN chmod +x /app/start.sh

ENV PATH=/root/.local/bin:$PATH
EXPOSE 8000

CMD ["/app/start.sh"]
