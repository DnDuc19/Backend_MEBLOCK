from fastapi import APIRouter
from services.block_to_code import convert_blockly_to_code
from pathlib import Path
import datetime

router = APIRouter(prefix="/api/blockly", tags=["Blockly"])

@router.post("/generate")
async def generate_code(blockly_data: dict):
    try:
        code = convert_blockly_to_code(blockly_data)
        output_dir = Path("code_python")
        output_dir.mkdir(exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = output_dir / f"code_{timestamp}.py"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)
        return {"generated_code": code, "saved_file": str(file_path)}
    except Exception as e:
        return {"error": str(e), "input": blockly_data}
