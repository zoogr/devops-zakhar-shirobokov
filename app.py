from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <html>
        <head><title>DevOps Homework</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>Привет из Docker-контейнера!</h1>
            <p>Приложение успешно собрано и опубликовано через GitLab CI/CD.</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)