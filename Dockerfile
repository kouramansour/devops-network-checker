FROM python:3.12-alpine

WORKDIR /app

COPY cibles.json check_reseau.py ./

CMD ["python", "check_reseau.py"]
