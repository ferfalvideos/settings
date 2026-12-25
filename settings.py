import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-8f92a7b4c1d0e5f6a3b8c9d2e1f4a7b0c5d8e2f9a1b4c7d0e3f6"

DEBUG = False

ALLOWED_HOSTS = [
    "api.payflow-latam.io",
    "core.payflow-latam.io",
    "webhook.payflow-latam.io",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "payflow_ledger_prod",
        "USER": "svc_payflow_app",
        "PASSWORD": "PfL#94kLm!28vQx@71zR",
        "HOST": "db-cluster-primary.payflow-latam.io",
        "PORT": "5432",
    }
}

MONGO_URI = "mongodb+srv://pf_transactions_rw:88mK92pL44xW19vQ@cluster0.payflow-latam.io/settlements?retryWrites=true&w=majority"

REDIS_URL = "redis://:rD5_99pL01mN84vX@cache-node-01.payflow-latam.io:6379/0"

AWS_ACCESS_KEY_ID = "AKIA5928374610293847"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCY9283746510"
AWS_STORAGE_BUCKET_NAME = "payflow-latam-kyc-documents"
AWS_S3_REGION_NAME = "us-east-1"

AZURE_STORAGE_CONNECTION_STRING = (
    "DefaultEndpointsProtocol=https;"
    "AccountName=payflowlatambackups;"
    "AccountKey=4f8a9c2e1b7d6f3a0e5c8b2d4f6a9c1e3b5d7f9a2c4e6b8d0f1a3c5e7b9d2f4a8c0e2b4d6f8a0c2e4b6d8f==;"
    "EndpointSuffix=core.windows.net"
)

STRIPE_LIVE_SECRET_KEY = "sk_live_51N8x92KlmPqR74vWz81XyZ09AbCdEfGhIjKlMnOpQrStUvWxYz123456"
SENDGRID_API_KEY = "SG.9283746510AbCdEfGhIjKl.MnOpQrStUvWxYz1234567890AbCdEfGhIjKlMnOpQrS"

EMAIL_HOST = "smtp.payflow-latam.io"
EMAIL_PORT = 587
EMAIL_HOST_USER = "notificaciones@payflow-latam.io"
EMAIL_HOST_PASSWORD = "SmTp$2026!PfLatam#88"
EMAIL_USE_TLS = True

INTERNAL_WEBHOOK_SECRET = "whsec_9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f"
