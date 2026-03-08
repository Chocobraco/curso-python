"""
DESAFIO
1. agregar pagina sobre mi
2. add otra route
3. implementar funicon de busqueda para publicaciones de blog
4. add paginacion desde la publicacion
"""

from flask import Flask, render_template

app = Flask(__name__)

posts = [
	{"id": 1, "title": "Introduction to Flask", "content": "Learn Flask basic.", "author": "Alice"},
	{"id": 2, "title": "Advanced Flask Routing", "content": "Understand dynamic routes.", "author": "Bob"}
]

@app.route('/')
def home():
	return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
	post = next((post for post in posts if post["id"] == post_id), None)
	if post:
		return render_template('post.html', post=post)
	return "<h1>Post Not Found</h1>", 404

if __name__ == '__main__':
	app.run(debug=True)
