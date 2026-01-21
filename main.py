from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio_1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        precio_tarro = 9000
        total_sin_desc = cantidad * precio_tarro
        descuento = 0
        if 18 <= edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        total_descuento = total_sin_desc * descuento
        total_pagar = total_sin_desc - total_descuento
        resultado = {
            'nombre': nombre,
            'total_sin_desc': total_sin_desc,
            'descuento': total_descuento,
            'total_pagar': total_pagar
        }
    return render_template('ejercicio_1.html', resultado=resultado)


@app.route('/ejercicio_2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']
        usuarios = {"juan": "admin", "pepe": "user"}
        if usuario in usuarios and usuarios[usuario] == contrasena:
            tipo = "Administrador" if usuario == "juan" else "Usuario"
            mensaje = f"Bienvenido {tipo} {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"
    return render_template('ejercicio_2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)
