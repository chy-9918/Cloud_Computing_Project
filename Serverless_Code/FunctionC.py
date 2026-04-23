import json
import requests

def handler(event, context):
    print("=== 1. 函数 C 开始运行 ===")
    
    # 拿数据
    try:
        body_str = event.decode('utf-8') if isinstance(event, bytes) else event
        event_dict = json.loads(body_str)
        data = json.loads(event_dict['body'])
        print(f"=== 2. 真正要发给 ECS 的数据: {data} ===")
    except Exception as e:
        print(f"解析数据失败: {e}")
        return f"Error: {e}"
    
    ecs_ip = "60.205.212.46"
    update_url = f"http://{ecs_ip}/api/update_status"
    
    try:
        resp = requests.post(update_url, json=data, timeout=5)
        print(f"=== 3. ECS 状态码: {resp.status_code} ===")
    except Exception as e:
        print(f"=== 连不上 ECS: {e} ===")
    
    return "Function C execution finished"