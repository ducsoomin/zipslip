FROM python:3.11-slim

# Tạo thư mục trong container
RUN mkdir -p /app/uploads /app/lab_unzip
WORKDIR /app

# Copy code lab vào container
COPY app.py /app/
COPY create_zip.py /app/

# Cài Flask
RUN pip install flask

# Expose port
EXPOSE 5000

# Chạy Flask
CMD ["python", "app.py"]
