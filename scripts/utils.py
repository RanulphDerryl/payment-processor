# utils.py

import logging
import uuid
import os
import json
import jwt

def generate_uuid():
    return str(uuid.uuid4())

def get_logger(name):
    return logging.getLogger(name)

def load_config(config_file):
    with open(config_file, 'r') as f:
        return json.load(f)

def generate_token(payload, secret_key):
    return jwt.encode(payload, secret_key, algorithm='HS256').decode('utf-8')

def validate_token(token, secret_key):
    try:
        return jwt.decode(token, secret_key, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        return False
    except jwt.InvalidTokenError:
        return False

def create_directory(path):
    try:
        os.makedirs(path)
    except FileExistsError:
        pass