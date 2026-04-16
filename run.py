from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, Purvi Parashar 2310DMTCSE15307 !'

app.run(host='0.0.0.0', port=8080 , debug=True)