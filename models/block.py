from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any, Union

class Block(BaseModel):
    type: str = Field(..., description="Loại block, ví dụ: event_whenstart, turn_on_led, wait_ms, ...")
    id: str = Field(..., description="ID duy nhất của block trong project")

    x: Optional[int] = Field(None, description="Vị trí X trên giao diện Blockly (tùy chọn)")
    y: Optional[int] = Field(None, description="Vị trí Y trên giao diện Blockly (tùy chọn)")

    fields: Optional[Dict[str, Any]] = Field(
        None, description="Các tham số hoặc giá trị đi kèm block, ví dụ: {'PIN': 13}"
    )

    # next là 1 block khác (đệ quy)
    next: Optional[Dict[str, "Block"]] = Field(
        None, description="Block kế tiếp (next block)"
    )

    # inputs có thể chứa nhiều nhánh con (đệ quy)
    inputs: Optional[Dict[str, Dict[str, "Block"]]] = Field(
        None, description="Các khối con (nested blocks)"
    )
    class Config:
        orm_mode = True

class BlocksRoot(BaseModel):
    languageVersion: int = Field(0, description="Phiên bản Blockly language")
    blocks: List[Block] = Field(..., description="Danh sách các block trong project")


class BlocklyModel(BaseModel):
    blocks: BlocksRoot

    class Config:
        orm_mode = True
