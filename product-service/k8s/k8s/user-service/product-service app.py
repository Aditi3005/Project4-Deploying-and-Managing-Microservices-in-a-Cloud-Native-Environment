from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Product Service Running"

@app.route("/products")
def products():
    return {
        "products": [
            {"id": 1, "name": "Laptop"},
            {"id": 2, "name": "Mobile"}
        ]
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
