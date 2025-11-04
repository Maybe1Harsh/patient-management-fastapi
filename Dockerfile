# Use official Python runtime as a parent image
FROM python:3.11-slim

# set working dir
WORKDIR /app

# copy only requirements first so pip install can be cached
COPY requirements.txt .

# install deps
RUN pip install --no-cache-dir -r requirements.txt

# copy application code
COPY . .

EXPOSE 8000
# default command (adjust to your app)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
