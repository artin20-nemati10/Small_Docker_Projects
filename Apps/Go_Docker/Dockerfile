FROM docker.devneeds.ir/golang:1.22-alpine AS builder

WORKDIR /app

COPY go.mod main.go ./

RUN CGO_ENABLED=0 go build -o server .

FROM docker.devneeds.ir/alpine

WORKDIR /app

COPY --from=builder /app/server .

RUN adduser -D appuser

USER appuser

EXPOSE 8081

CMD ["./server"]
