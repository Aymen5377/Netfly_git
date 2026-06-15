import urllib.request
import urllib.parse
import json

# 📌 الذاكرة الافتراضية لحساب ugeen
current_credentials = {
    "host": "http://ugeen.live:8080",
    "user": "Ugeen_VIPG9HaSj",
    "pass": "xxZ4qB"
}

# 🎭 بصمة التنكر القوية لمنع حظر السيرفر الأصلي
SPOOF_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 10; samsung SM-P610 Build/QP1A.190711.020) IPTV/9.1.15",
    "Referer": "http://23370wa.xyz/"
}

def handler(event, context):
    global current_credentials
    path = event.get("path", "")
    query_params = event.get("queryStringParameters", {})
    
    # 🌟 1. مسار جلب قائمة القنوات: /my_list.m3u
    if "my_list.m3u" in path:
        base_host = current_credentials["host"].strip().rstrip('/')
        api_url = f"{base_host}/get.php?username={current_credentials['user']}&password={current_credentials['pass']}&type=m3u_plus"
        
        try:
            req = urllib.request.Request(api_url, headers=SPOOF_HEADERS)
            with urllib.request.urlopen(req, timeout=15) as response:
                m3u_text = response.read().decode('utf-8', errors='ignore')
                
            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "text/plain; charset=utf-8",
                    "Access-Control-Allow-Origin": "*"
                },
                "body": m3u_text
            }
        except Exception as e:
            return {
                "statusCode": 500,
                "body": f"❌ خطأ اتصال بسيرفر يوجين: {str(e)}"
            }
            
    # 🌟 2. مسار التجديد والتحديث التلقائي: /update_auth
    elif "update_auth" in path:
        new_host = query_params.get('host')
        new_user = query_params.get('user')
        new_pass = query_params.get('pass')
        
        if new_host and new_user and new_pass:
            current_credentials["host"] = new_host
            current_credentials["user"] = new_user
            current_credentials["pass"] = new_pass
            return {
                "statusCode": 200,
                "body": f"✅ تم التجديد بنجاح! السيرفر النشط: {new_host}"
            }
        return {"statusCode": 400, "body": "❌ خطأ في المتغيرات المرسلة"}

    return {
        "statusCode": 200,
        "body": "🛰️ Netlify Serverless IPTV Proxy is running perfectly via GitHub!"
    }
