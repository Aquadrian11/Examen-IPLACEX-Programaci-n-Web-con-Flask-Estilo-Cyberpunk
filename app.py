from flask import Flask, render_template, request

app = Flask(__name__)


# Ruta principal: Menú
@app.route('/')
def index():
    return render_template('index.html')


# Ruta Ejercicio 1: Cálculo de compras
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Capturamos los datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        # Constantes y cálculos base
        precio_tarro = 9000
        total_sin_descuento = precio_tarro * cantidad

        # Lógica de descuento limpia
        descuento = 0
        if 18 <= edad <= 30:
            descuento = 0.15  # 15% de descuento
        elif edad > 30:
            descuento = 0.25  # 25% de descuento

        monto_descuento = total_sin_descuento * descuento
        total_pagar = total_sin_descuento - monto_descuento

        # Convertimos el decimal a porcentaje entero (ej: 0.15 -> 15)
        porcentaje = int(descuento * 100)

        return render_template('ejercicio1.html',
                               nombre=nombre,
                               total_sin_descuento=total_sin_descuento,
                               monto_descuento=monto_descuento,
                               total_pagar=total_pagar,
                               porcentaje=porcentaje,  # Enviamos el porcentaje al HTML
                               calculado=True)

    return render_template('ejercicio1.html', calculado=False)


# Ruta Ejercicio 2: Inicio de Sesión
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        # Diccionario simulando una base de datos de usuarios para código más limpio
        usuarios_registrados = {
            "juan": {"pass": "admin", "rol": "administrador"},  # [cite: 38, 40]
            "pepe": {"pass": "user", "rol": "usuario"}  # [cite: 39, 41]
        }

        # Verificación directa
        if usuario in usuarios_registrados and usuarios_registrados[usuario]["pass"] == password:
            rol = usuarios_registrados[usuario]["rol"]
            mensaje = f"Bienvenido {rol} {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"  # [cite: 44]

        return render_template('ejercicio2.html', mensaje=mensaje)

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)