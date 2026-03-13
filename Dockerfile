FROM python:3.9-slim
# تثبيت محرك ffmpeg داخل السيرفر
RUN apt-get update && apt-get install -y ffmpeg && apt-get clean
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# تشغيل السيرفر على البورت 8080
EXPOSE 8080
CMD ["python", "app.py"]
