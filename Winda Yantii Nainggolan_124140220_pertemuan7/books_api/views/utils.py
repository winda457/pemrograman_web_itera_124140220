from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound


def parse_json(request):
    """Baca body JSON; kembalikan 400 jika JSON tidak valid / bukan object."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json={'errors': {'body': ['JSON payload must be an object']}})
    return payload


def load_or_400(schema, payload):
    """Validasi payload dengan Marshmallow; kembalikan 400 jika tidak valid."""
    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})


def not_found(resource):
    return HTTPNotFound(json={'errors': {'detail': [f'{resource} not found']}})
