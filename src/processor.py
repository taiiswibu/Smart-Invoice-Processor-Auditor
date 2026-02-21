import ollama
import json

class InvoiceProcessor:
    def extract_info(self, raw_text):
        prompt = f"""
Bạn là chuyên gia phân tích hóa đơn EVN. Trích xuất thông tin sau thành JSON:
{raw_text}

Các trường bắt buộc:
- customer_name: Tên khách hàng
- customer_code: Mã khách hàng (bắt đầu bằng PD, PE, PH)
- total_amount: Tổng tiền thanh toán (chỉ lấy số)
- date: Ngày hóa đơn (DD/MM/YYYY)
- category: Phân loại (Điện, Nước, Mua sắm, Ăn uống)

Chỉ trả về mã JSON duy nhất.
"""
        response = ollama.generate(model='qwen2.5-coder:1.5b', prompt=prompt)
        try:
            clean = response['response'].replace('```json','').replace('```','').strip()
            return json.loads(clean)
        except:
            return {"error": "AI parse failed", "raw": response['response']}