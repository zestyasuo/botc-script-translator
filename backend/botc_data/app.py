from botc_data.transform.service import getTranslatedInfo
from botc_data.source.service import (
    build_source_catalog,
    expand_script_with_source_info,
    get_source_character,
)
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app)


def _source_error_response(error: RuntimeError):
    return jsonify({'error': str(error)}), 503

@app.route('/api/translate', methods=['POST'])
def transform_json():
    input_data = request.get_json()

    if not input_data:
        return jsonify({'error': 'Invalid JSON input'}), 400

    result = getTranslatedInfo(input_data)

    return jsonify(result)

@app.route('/api/ping', methods=['GET'])
def ping():
    return jsonify("pong")


@app.route('/api/source/characters', methods=['GET'])
def source_characters():
    try:
        return jsonify(build_source_catalog())
    except RuntimeError as error:
        return _source_error_response(error)


@app.route('/api/source/characters/<role_id>', methods=['GET'])
def source_character(role_id: str):
    try:
        character = get_source_character(role_id)
    except RuntimeError as error:
        return _source_error_response(error)
    if character is None:
        return jsonify({'error': f'Unknown character id: {role_id}'}), 404
    return jsonify(character)


@app.route('/api/source/script', methods=['POST'])
def source_script():
    input_data = request.get_json()

    if not isinstance(input_data, list):
        return jsonify({'error': 'Invalid JSON input: expected array'}), 400

    try:
        return jsonify(expand_script_with_source_info(input_data))
    except RuntimeError as error:
        return _source_error_response(error)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
