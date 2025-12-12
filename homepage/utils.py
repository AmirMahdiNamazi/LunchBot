# utils.py
def decode_escapes(data):
    """
    تبدیل escape sequences مثل \u00b0 به کاراکتر واقعی
    """
    if isinstance(data, dict):
        return {key: decode_escapes(value) for key, value in data.items()}
    elif isinstance(data, list):
        return [decode_escapes(item) for item in data]
    elif isinstance(data, str):
        return bytes(data, "utf-8").decode("unicode_escape")
    return data
