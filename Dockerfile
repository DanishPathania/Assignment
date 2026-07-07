FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files to container working directory
COPY . .

# Ensure data.csv is included in the image.
# If data.csv was not present in the host's directory during the build process,
# this command will dynamically generate a valid sample dataset.
RUN python -c "import os; from generate_sample_data import generate_data; generate_data() if not os.path.exists('data.csv') else print('Using existing data.csv')"

# Define default execution command
CMD ["python", "run.py", "--input", "data.csv", "--config", "config.yaml", "--output", "metrics.json", "--log-file", "run.log"]
