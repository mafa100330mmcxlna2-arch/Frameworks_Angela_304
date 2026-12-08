from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">SUMA</a>
<br>
    return <a href="/resta">RESTA</a>
<br>
    return <a href="/Multiplicacion">MULTIPLICACION</a>
<br>
    return <a href="/division">DIVISION</a>
    """
@app.route("/s")
def s():

    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2
    return f"""
    <h1>Suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} + {numero2} = {resultado}</h1>
    """


