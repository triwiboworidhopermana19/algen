
from os import getenv
from flask import Flask
from flask_cors import CORS
from flask_restful import Api

from app.main.main_resource import MainResource


app = Flask(__name__)

app.app_context().push()

CORS(app, resources={r"/api/*": {"origins": "*"}})

api = Api(app)

api.add_resource(MainResource, "/api/optimize-k-parameter")

if __name__ == '__main__':
    app.run(debug=bool(getenv('FLASK_ENV', 'development') == 'development'))
