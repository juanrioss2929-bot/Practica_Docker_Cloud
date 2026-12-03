
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <html>
        <head>
            <title>Proyecto CI/CD</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 100px;">
            <h1>¡Proyecto CI/CD funcionando!</h1>
            <h2>Aplicación Python con Docker</h2>
            <p>Despliegue automatizado con GitHub Actions.</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(
        estado="Correcto",
        aplicacion="Practica Docker Cloud"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
