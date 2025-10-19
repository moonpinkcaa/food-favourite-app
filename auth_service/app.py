from flask import Flask, request, jsonify
import jwt, datetime, os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if data['username'] == 'admin' and data['password'] == '1234':
        token = jwt.encode(
            {'user': data['username'], 'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=3600)},
            SECRET_KEY, algorithm='HS256'
        )
        return jsonify({'token': token})
    return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(port=5001, debug=True)
