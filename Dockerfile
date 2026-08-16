FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Set environment variable placeholder
ENV ANTHROPIC_API_KEY=""

# Default command
CMD ["python", "main.py", "review", "--file", "examples/vulnerable_code.py"]
