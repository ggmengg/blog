from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 模擬資料庫
posts = [
    {"id": 1, "title": "第一篇文章", "author": "承祐", "content": "這是我的第一篇部落格文章！"},
    {"id": 2, "title": "Flask 教學", "author": "ChatGPT", "content": "Flask 是個輕量又強大的 Python Web 框架。"}
]

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def show_post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post:
        return render_template('post.html', post=post)
    return "找不到這篇文章", 404

@app.route('/new', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        content = request.form['content']
        new_id = len(posts) + 1
        posts.append({"id": new_id, "title": title, "author": author, "content": content})
        return redirect(url_for('index'))
    return render_template('new_post.html')

if __name__ == '__main__':
    app.run(debug=True)
