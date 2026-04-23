import json
import oss2
import requests

def handler(event, context)
    # 1. 解析 OSS 触发事件
    evt = json.loads(event)
    
    oss_info = evt['events'][0]['oss'] 
    
    bucket_name = oss_info['bucket']['name']
    object_key = oss_info['object']['key']

    # 2. 从 OSS 读取前端传上来的 JSON 文件
    auth = oss2.StsAuth(context.credentials.access_key_id, context.credentials.access_key_secret, context.credentials.security_token)
    endpoint = 'oss-cn-beijing-internal.aliyuncs.com' 
    bucket = oss2.Bucket(auth, endpoint, bucket_name)
    
    content = bucket.get_object(object_key).read()
    data = json.loads(content)

    # 3. 呼叫函数 B (ProcessingFunction)
    b_url = httpsprocessfunction-vfxlrsonsa.cn-beijing.fcapp.run
    
    try
        requests.post(b_url, json=data, timeout=5)
    except Exception as e
        print(fFailed to call Function B {str(e)})

    return Function A triggered by OSS and passed data to Function B