
from os import getenv
from flask import Flask
from flask_cors import CORS
from flask_restful import Api
from api.app.healty.healty_resource import HealtyResource

from app.main.main_resource import MainResource


app = Flask(__name__)

app.app_context().push()

CORS(app)

api = Api(app)

api.add_resource(MainResource, "/optimize-k-parameter")
api.add_resource(HealtyResource, "/check-healty")

if __name__ == '__main__':
    app.run(debug=bool(getenv('FLASK_ENV', 'development') == 'development'))
