"""Example vulnerable code for testing the AI Code Review Agent"""

import sqlite3
from flask import Flask, request

app = Flask(__name__)


@app.route('/user')
def get_user():
    """Vulnerable to SQL injection"""
    user_id = request.args.get('id')

    # SQL Injection vulnerability
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"  # Unsafe!
    cursor.execute(query)

    result = cursor.fetchone()
    return {'user': result}


@app.route('/search')
def search():
    """Inefficient nested loop - O(n²) complexity"""
    items = list(range(1000))
    results = []

    # Performance issue: nested loops
    for i in items:
        for j in items:
            if i == j:
                results.append(i)

    return {'results': results}


def process_data(data):
    """Missing error handling and documentation"""
    # No docstring
    # No input validation
    # No error handling
    result = data['value'] * 2  # Will crash if 'value' key missing
    return result


# Hardcoded credentials - security issue
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"


class UserManager:
    """Poor error handling and no input validation"""

    def create_user(self, username, password):
        # No password strength validation
        # No input sanitization
        user = {
            'username': username,
            'password': password  # Storing password in plain text!
        }
        return user

    def delete_user(self, user_id):
        # No authorization check
        # No confirmation
        pass


if __name__ == '__main__':
    # Debug mode enabled in production - security risk
    app.run(debug=True, host='0.0.0.0')
