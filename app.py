from flask import Flask, jsonify
app = Flask(__name__)
posts = [
 {
 "id": 1,
 "title": "Welcome Post",
 "content": "This is the first forum post."
 },
 {
 "id": 2,
 "title": "Python Basics",
 "content": "Python is beginner friendly."
 },
 {
 "id": 3,
 "title": "REST API",
 "content": "REST APIs help applications communicate."
 }
]
@app.route('/')
def home():
 return "Forum API Running Successfully"
@app.route('/posts', methods=['GET'])
def get_posts():
 return jsonify(posts)
if __name__ == '__main__':
 app.run(debug=True)