FROM python:3.12-alpine

# 2. Set useful environment variables for Python in Docker
# Prevents .pyc file creation and outputs logs directly to the terminal
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Working directory inside the container (just like in Node)
WORKDIR /app 

# 4. Install essential system dependencies
RUN apk update && apk add --no-cache \
    gcc \
    musl-dev \
    libffi-dev

# 5. Copy and install the Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir ruff

# 6. Copy the rest of the project code
COPY . .

# 7. Expose the standard Django port
EXPOSE 8000

# 8. Startup command for development, if manage.py is missing, create the Django project on the fly
CMD ["sh", "-c", "if [ ! -f manage.py ]; then django-admin startproject config .; fi && python manage.py runserver 0.0.0.0:8000"]