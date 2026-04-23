import json
import requests

def handler(event, context):
    # 1. HTTP触发器
    try:
        body = event.decode('utf-8') if isinstance(event, bytes) else event
        event_dict = json.loads(body)
        data = json.loads(event_dict['body'])
    except Exception as e:
        return f"Error parsing input: {str(e)}"

    # 2. 执行业务逻辑
    title = data.get('title', '')
    desc = data.get('description', '')
    fname = data.get('filename', '')
    sub_id = data.get('id')

    status = "READY"
    note = "All checks passed!"

    if not title or not desc or not fname:
        status = "INCOMPLETE"
        note = "Missing required fields."
    elif len(desc) < 30 or not fname.lower().endswith(('.jpg', '.jpeg', '.png')):
        status = "NEEDS REVISION"
        note = "Description too short (min 30) or invalid file extension."

    result = {
        "id": sub_id,
        "status": status,
        "note": note
    }

    # 3. 传给 C
    c_url = "https://resultufunction-qkvgsptufd.cn-beijing.fcapp.run"
    try:
        requests.post(c_url, json=result, timeout=5)
    except Exception as e:
        return f"Failed to call Function C: {str(e)}"

    return "Function B processed successfully"