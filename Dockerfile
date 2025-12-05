FROM mcr.microsoft.com/playwright/python:v1.40.0-jammy

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install browser
RUN playwright install chromium

# Copy application
COPY . .

# Timezone
ENV TZ=Asia/Jakarta
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

# Environment
ENV TIKTOK_COOKIES=""
ENV TIKTOK_TARGET_USERNAME=""
ENV TIKTOK_DM_MESSAGE="Halo ini pesan otomatis"
ENV PORT=8080

EXPOSE 8080

CMD ["python", "server.py"]
