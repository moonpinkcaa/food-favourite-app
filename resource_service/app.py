from flask import Flask, request, jsonify
import jwt, os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")

@app.route('/favourite', methods=['GET'])
def get_favourite():
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({'message': 'Token missing'}), 403
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({'favourite_foods': ['Nasi Goreng', 'Sate Ayam', 'Bakso']})
    except jwt.ExpiredSignatureError:
        return jsonify({'message': 'Token expired'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'message': 'Invalid token'}), 401

if __name__ == '__main__':
    app.run(port=5002, debug=True)

