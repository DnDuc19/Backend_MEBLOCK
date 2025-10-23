from fastapi import FastAPI
from api.blockly import router as blockly_router
import requests
import json

app = FastAPI()
app.include_router(blockly_router)

@app.on_event("startup")
def test_blockly_generation():
    """Tự động gửi file JSON mẫu đến API khi server khởi động."""
    url = "http://127.0.0.1:8000/api/blockly/generate"
    json_path = "test/test.json"

    import threading, time
    def delayed_test():
        time.sleep(2)  
        with open(json_path) as f:
            data = json.load(f)
        requests.post(url, json=data)
    threading.Thread(target=delayed_test).start()
