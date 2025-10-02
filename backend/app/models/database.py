#kết nối MongoDB bằng motor

# app/models/database.py
from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongo:27017")
MONGO_DB = os.getenv("MONGO_DB", "ocrdb")

client = AsyncIOMotorClient(MONGO_URL)
db = client[MONGO_DB]
# db là đối tượng database, có thể dùng để truy cập các collection
# Ví dụ: db.ocr_results để truy cập collection ocr_results