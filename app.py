from flask import Flask, jsonify, request


app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Flask API!"

@app.route('/event')
def hii():
    return "hiiii"

@app.route('/api/data', methods=['GET'])
def get_data():
    sample_data = {
        'name': 'John Doe',
        'age': 30,
        'city': 'New York'
    }
    return jsonify(sample_data)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)