from textwrap import indent

def convert_block(block: dict, declared_pins=None) -> str:
    if declared_pins is None:
        declared_pins = set()

    if not block:
        return ""

    btype = block.get("type")
    next_block = block.get("next", {}).get("block")

    code = ""

    if btype == "event_whenstart":
        next_code = convert_block(next_block, declared_pins)
        setup_code = "\n".join([f"{pin} = Pin({num}, Pin.OUT)" for num, pin in declared_pins])
        return (
            "from machine import Pin\n"
            "from time import sleep_ms\n\n"
            f"{setup_code}\n\n"
            "def main():\n"
            f"{indent(next_code, '    ')}\n\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        )

    elif btype == "turn_on_led":
        pin = block["fields"]["PIN"]
        var_name = f"led_{pin}"
        declared_pins.add((pin, var_name))
        code = f"{var_name}.value(1)"
        if next_block:
            code += "\n" + convert_block(next_block, declared_pins)

    elif btype == "turn_off_led":
        pin = block["fields"]["PIN"]
        var_name = f"led_{pin}"
        declared_pins.add((pin, var_name))
        code = f"{var_name}.value(0)"
        if next_block:
            code += "\n" + convert_block(next_block, declared_pins)

    elif btype in ["relay_on", "relay_off"]:
        pin = block["fields"]["PIN"]
        var_name = f"relay_{pin}"
        declared_pins.add((pin, var_name))
        state = 1 if btype == "relay_on" else 0
        code = f"{var_name}.value({state})"
        if next_block:
            code += "\n" + convert_block(next_block, declared_pins)

    elif btype == "wait_ms":
        ms = block["fields"]["MS"]
        code = f"sleep_ms({ms})"
        if next_block:
            code += "\n" + convert_block(next_block, declared_pins)

    else:
        code = f"# Unknown block: {btype}"

    return code


def convert_blockly_to_code(block_json: dict) -> str:
    blocks = block_json.get("blocks", {}).get("blocks", [])
    if not blocks:
        return "# No blocks found"

    code_lines = [convert_block(block) for block in blocks]
    return "\n".join(code_lines)
