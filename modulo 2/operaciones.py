from flask import flask
app = flask(__name__)
@app.route("/")
def inicio():
    return """<a herf="/suma">suma</a>
              <a herf="/resta">resta</a>
              <a herf="/divicion">divicion</a>
              <a herf="/multiplicacion">multiplicacion</a>
    """
app.route("/suma")
def sumar():
    numero1 = 5
    numero1 = 3
    resultado = numero1 + numero2
    return f"""
    <h1>suma  de dos numeros con flask y jinja</h1>
    <h1>{numero1} + {numero2} = {resultado}</h1>
    """
    app.route("/resta")
def sumar():
    numero1 = 5
    numero1 = 3
    resultado = numero1 - numero2
    return f"""
    <h1>la resta de dos numeros con flask y jinja</h1>
    <h1>{numero1} - {numero2} = {resultado}</h1>
    """
       """
    app.route("/divicion")
def sumar():
    numero1 = 5
    numero1 = 3
    resultado = numero1/numero2
    return f"""
    <h1>la divicion de dos numeros con flask y jinja</h1>
    <h1>{numero1}/{numero2} = {resultado}</h1>
    """
       """
    app.route("/multiplicacion")
def sumar():
    numero1 = 5
    numero1 = 3
    resultado = numero1 * numero2
    return f"""
    <h1>la multiplicacion de dos numeros con flask y jinja</h1>
    <h1>{numero1}*{numero2} = {resultado}</h1>
    """