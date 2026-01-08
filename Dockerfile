FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install django
RUN python manage.py migrate
CMD ["python","manage.py","runserver","0.0.0.0:8000"]
