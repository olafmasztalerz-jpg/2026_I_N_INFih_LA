from flask import Flask, request
from hello_world import app
from hello_world.formater import get_formatted, SUPPORTED, PLAIN

moje_imie = "Olaf"
msg = "Hello World!"


@app.route('/')
def index():
    output = request.args.get('output')
    if not output:
        output = PLAIN
    name = request.args.get('name')
    if not name:
        name = moje_imie
    return get_formatted(msg, name, output.lower())


@app.route('/outputs')
def supported_output():
<<<<<<< HEAD
    return ", ".join(SUPPORTED)

=======
    return ", ".join(SUPPORTED)
>>>>>>> parent of 6423f2c (dalsze poprawki formatera)
