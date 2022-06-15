from typing_extensions import Self
from flask_restful import Resource


class HealtyResource(Resource):
    def get(self: Self):
        return {
            "message": "Healty"
        }, 200
