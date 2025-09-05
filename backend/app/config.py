import os
from dataclasses import dataclass

@dataclass
class Settings:
    S3_BUCKET: str = os.getenv("S3_BUCKET", "ocr-uploads")
    S3_ENDPOINT_URL: str = os.getenv("S3_ENDPOINT_URL", "http://minio:9000")
    S3_REGION: str = os.getenv("S3_REGION", "us-east-1")
    APP_PORT: int = int(os.getenv("APP_PORT", "8080"))

settings = Settings()
