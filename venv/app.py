from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Hello AARAV KYLE WAKKAR </h1>"

if __name__ == '__main__':
    # host=0.0.0.0 lets Windows (and other devices) reach it
    app.run(host='0.0.0.0', port=5000, debug=True)
