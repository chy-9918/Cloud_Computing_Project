import os, json, oss2, pymysql
from flask import Flask, request, jsonify

app = Flask(__name__)

# 配置信息
OSS_ACCESS_KEY_ID = 'YOUR_ACCESS_KEY_ID'
OSS_ACCESS_KEY_SECRET = 'YOUR_ACCESS_KEY_SECRET'
OSS_BUCKET_NAME = 'poster-data-storage-001'
OSS_ENDPOINT = 'oss-cn-beijing.aliyuncs.com'

# 1. 提交接口（网页调用）
@app.route('/api/submit', methods=['POST'])
def handle_submit():
    data = request.json
    try:
        conn = pymysql.connect(host='db_service', user='root', password='password', database='poster_db', charset='utf8mb4')
        cursor = conn.cursor()
        sql = "INSERT INTO submissions (title, description, filename) VALUES (%s, %s, %s)"
        cursor.execute(sql, (data.get('title'), data.get('description'), data.get('filename')))
        conn.commit()
        submission_id = cursor.lastrowid
        conn.close()

        auth = oss2.Auth(OSS_ACCESS_KEY_ID, OSS_ACCESS_KEY_SECRET)
        bucket = oss2.Bucket(auth, OSS_ENDPOINT, OSS_BUCKET_NAME)
        data['id'] = submission_id
        bucket.put_object(f'submissions/{submission_id}.json', json.dumps(data, ensure_ascii=False))

        return jsonify({"id": submission_id, "status": "PENDING"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 2. 状态更新接口（Serverless调用）
@app.route('/api/update_status', methods=['POST'])
def update_status():
    data = request.json
    sub_id = data.get('id')
    new_status = data.get('status')
    note = data.get('note')
    try:
        conn = pymysql.connect(host='db_service', user='root', password='password', database='poster_db', charset='utf8mb4')
        cursor = conn.cursor()
        sql = "UPDATE submissions SET status = %s, note = %s WHERE id = %s"
        cursor.execute(sql, (new_status, note, sub_id))
        conn.commit()
        conn.close()
        return jsonify({"message": "OK"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
