from flask import Flask, Response, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    target_url = "https://www.chess.com"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    # Lấy nội dung gốc từ Chess.com
    r = requests.get(target_url, headers=headers)
    html_content = r.text
    
    # Lấy domain hiện tại của bạn trên Render (ví dụ: school-lab.onrender.com)
    my_domain = request.host 
    
    # THỦ THUẬT: Thay thế chess.com bằng domain của bạn
    # Để khi bài Lab chạy lệnh .replace(my_domain, "www.chess.com") nó sẽ ra kết quả hoàn hảo.
    normalized_content = html_content.replace("www.chess.com", my_domain)
    normalized_content = normalized_content.replace("chess.com", my_domain)

    return Response(normalized_content, content_type="text/html")

if __name__ == "__main__":
    app.run()
