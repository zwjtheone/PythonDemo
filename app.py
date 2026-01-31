from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>我的 Web 应用</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
            max-width: 500px;
            width: 100%;
        }
        h1 { color: #333; margin-bottom: 20px; text-align: center; }
        .info { background: #f8f9fa; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        .info p { margin: 10px 0; color: #666; }
        .info span { color: #667eea; font-weight: bold; }
        .ip-info { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; }
        .ip-info p { margin: 5px 0; }
        .ip-info span { font-weight: bold; }
        .status { margin-top: 20px; padding: 15px; background: #d4edda; border-radius: 8px; color: #155724; text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Flask Web 应用</h1>
        <div class="info">
            <p>📝 应用状态: <span>运行中</span></p>
            <p>🐍 Python 版本: <span>{{ python_version }}</span></p>
            <p>🌐 请求方法: <span>{{ request.method }}</span></p>
            <p>📍 客户端 IP: <span>{{ request.remote_addr }}</span></p>
        </div>
        <div class="ip-info">
            <p>🌍 你的 IP: <span>{{ request.remote_addr }}</span></p>
            <p>📡 服务器时间: <span>{{ current_time }}</span></p>
        </div>
        <div class="status">
            ✅ Nginx + Flask + Gunicorn 运行正常！
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    from datetime import datetime
    import sys
    return render_template_string(HTML_TEMPLATE,
                                  python_version=sys.version.split()[0],
                                  current_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                                  request=request)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
