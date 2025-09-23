import os
from dotenv import load_dotenv
from flask import Flask

from board import pages, posts

# Load environment variables dari .env
load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Load semua environment variable yang diawali FLASK_ ke config Flask
    app.config.from_prefixed_env()

    app.register_blueprint(pages.bp)
    app.register_blueprint(posts.bp)

    # Cek apakah environment dan database terbaca
    print(f"Current Environment: {os.getenv('ENVIRONMENT')}")
    print(f"Using Database: {app.config.get('DATABASE')}")
    
    return app
