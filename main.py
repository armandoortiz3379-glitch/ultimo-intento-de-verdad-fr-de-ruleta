from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

numeros_ruleta = list(range(37))

rojos = [
1,3,5,7,9,11,13,15,17,
19,21,23,25,27,29,31,33,35
]

negros = [
2,4,6,8,10,11,12,14,16,
18,20,22,24,26,28,30,32,34,36
]

docena1 = list(range(1, 13))
docena2 = list(range(13, 25))
docena3 = list(range(25, 37))


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/girar", methods=["POST"])
def girar():

    datos = request.get_json()

    tipo = datos.get("tipo")
    eleccion = datos.get("eleccion")

    resultado = random.choice(numeros_ruleta)

    mensaje = ""

    # DOCENA
    if tipo == "docena":

        if eleccion == "1":
            grupo = docena1

        elif eleccion == "2":
            grupo = docena2

        elif eleccion == "3":
            grupo = docena3

        else:
            return jsonify({
                "resultado": resultado,
                "mensaje": "Docena inválida"
            })

        if resultado in grupo:
            mensaje = "¡Ganaste! Probabilidad: 32.4%"
        else:
            mensaje = "Perdiste"

    # NUMERO
    elif tipo == "numero":

        try:
            numero_usuario = int(eleccion)

        except ValueError:

            return jsonify({
                "resultado": resultado,
                "mensaje": "Número inválido"
            })

        if numero_usuario < 0 or numero_usuario > 36:

            return jsonify({
                "resultado": resultado,
                "mensaje": "Número fuera de rango"
            })

        if resultado == numero_usuario:
            mensaje = "¡Ganaste! Probabilidad: 2.7%"
        else:
            mensaje = "Perdiste"

    # ROJO
    elif tipo == "rojo":

        if resultado in rojos:
            mensaje = "¡Ganaste! Probabilidad: 48.6%"
        else:
            mensaje = "Perdiste"

    # NEGRO
    elif tipo == "negro":

        if resultado in negros:
            mensaje = "¡Ganaste! Probabilidad: 48.6%"
        else:
            mensaje = "Perdiste"

    # PARES
    elif tipo == "pares":

        if resultado != 0 and resultado % 2 == 0:
            mensaje = "¡Ganaste! Probabilidad: 48%"
        else:
            mensaje = "Perdiste"

    # IMPARES
    elif tipo == "impares":

        if resultado % 2 == 1:
            mensaje = "¡Ganaste! Probabilidad: 48.6%"
        else:
            mensaje = "Perdiste"

    else:

        mensaje = "Apuesta inválida"

    return jsonify({
        "resultado": resultado,
        "mensaje": mensaje
    })


if __name__ == "__main__":
    app.run()