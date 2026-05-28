FROM python:3.11-slim
WORKDIR /app
COPY backend/ .
RUN pip install flask flask-cors requests python-dotenv
EXPOSE 5000
CMD ["python", "app.py"]
