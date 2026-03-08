# Desafio
"""
1. Crea otra ruta '/about'
2. Crear pagina de error 404 usando @app.errorhandler(404)
"""

from flask import Flask, render_template

# CREATE FLASK APP
app = Flask(__name__)

# Define a Route
@app.route('/')
def home():
    return render_template('index.html')

# Greeting route
@app.route('/greet/<name>')
def greet(name):
	return render_template('greet.html', name=name)

# run the app
if __name__ == '__main__':
    app.run(debug=True)
