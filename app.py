from flask import Flask, render_template

app = Flask(__name__)

# 模擬資料庫中的部落格文章
posts = [
    {
        "id": 1,
        "title": "我的第一篇文章",
        "author": "Rebecca",
        "content": "這是我第一篇使用 Flask 建立的部落格文章！"
    },
    {
        "id": 2,
        "title": "學習 Flask 的心得",
        "author": "Rebecca",
        "content": "Flask 真的是一個輕量又靈活的 Python 網頁框架。"
    }
]

# 首頁：顯示所有文章
@app.route("/")
def home():
    return render_template("index.html", posts=posts)

# 文章頁面：根據文章 ID 顯示單篇文章 
@app.route("/post/<int:post_id>")
def show_post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post:
        return render_template("post.html", post=post)
    else:
        return "文章不存在!", 404

if __name__ == "__main__":
    app.run(debug=True)
