# 1. Start with a base Operating System that has Python 3.11 installed
# "Slim" means it's a lightweight version (good for production)
FROM python:3.11-slim

# 2. Set the working directory inside the container
# (This is like creating a folder named /app inside the imaginary computer)
WORKDIR /app

# 3. Copy just the requirements file first
# (We do this separately to speed up re-building later - this is called "Caching")
COPY requirements.txt .

# 4. Install the dependencies inside the container
# --no-cache-dir keeps the image small
RUN pip install --no-cache-dir -r requirements.txt

# 5. Now copy the rest of your code (main.py, ai_debugger.py, etc.)
COPY . .

# 6. Tell Docker that this app listens on port 8000
EXPOSE 8000

# 7. The command to run when the container starts
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]