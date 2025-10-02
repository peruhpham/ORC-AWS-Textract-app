#lưu/lấy document vào MongoDB

# app/services/ocr_store.py
from app.models.database import db
from typing import Dict, Any

COLNAME = "ocr_results"

async def save_ocr_result(job_id: str, result: Dict[str, Any]):
    """
    Lưu document:
      {
        _id: job_id,
        status: "COMPLETED",
        result: <raw textract json>,
        created_at: <iso>
      }
    """
    doc = {
        "_id": job_id,
        "status": "COMPLETED",
        "result": result
    }
    await db[COLNAME].insert_one(doc)

async def get_status(job_id: str):
    doc = await db[COLNAME].find_one({"_id": job_id}, {"status": 1})
    if not doc:
        return {"status": "NOT_FOUND"}
    return {"status": doc.get("status", "UNKNOWN")}

async def get_result(job_id: str):
    doc = await db[COLNAME].find_one({"_id": job_id}, {"result": 1})
    if not doc:
        return {"error": "Job not found"}
    return doc.get("result", {})
# Có thể thêm các hàm khác để cập nhật status, xóa document, v.v. nếu cần.
# Nhưng trong ví dụ đơn giản này, ta chỉ cần các hàm cơ bản trên.