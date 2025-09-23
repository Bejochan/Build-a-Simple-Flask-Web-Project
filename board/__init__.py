import os
from dotenv import load_dotenv
from flask import Flask

<<<<<<< HEAD
from board import pages, posts, database

=======


# Load environment variables dari .env
>>>>>>> b4b711ca0e6b1484a66bc44ed5c733cb6b8ad12a
load_dotenv()

def create_app():
    app = Flask(__name__)
<<<<<<< HEAD
    app.config.from_prefixed_env()

    database.init_app(app)

    app.register_blueprint(pages.bp)
    app.register_blueprint(posts.bp)
    print(f"Current Environment: {os.getenv('ENVIRONMENT')}")
    print(f"Using Database: {app.config.get('DATABASE')}")
=======

>>>>>>> b4b711ca0e6b1484a66bc44ed5c733cb6b8ad12a
    return app
