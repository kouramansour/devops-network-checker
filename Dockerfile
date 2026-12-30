FROM python:3.12-alpine
RUN adduser -D appuser
WORKDIR /app
COPY cibles.json check_reseau.py ./
USER appuser
CMD ["python", "check_reseau.py"]
