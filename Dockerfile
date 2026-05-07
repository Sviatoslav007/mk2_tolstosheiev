FROM python:3.12-slim

ENV STUDENT_SURNAME="Tolstosheiev"

WORKDIR /tolstosheiev

COPY 13_tolstosheiev.py .
COPY 13_tolstosheiev_env.py .

CMD ["sh"]
