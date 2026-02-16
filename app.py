from flask import Flask

app = Flask(__name__)

# Ruta principal
@app.route('/')
def inicio():
    return '''
    <html>
    <head>
        <title>TechZone - Inventario Inteligente</title>
        <style>
            body {
                background-color: #0f0f0f;
                color: #00f7ff;
                font-family: Arial, Helvetica, sans-serif;
                text-align: center;
                padding-top: 100px;
            }
            h1 {
                font-size: 50px;
                text-transform: uppercase;
            }
            p {
                font-size: 20px;
                color: #ffffff;
            }
            .btn {
                display: inline-block;
                padding: 15px 30px;
                margin-top: 20px;
                background: #00f7ff;
                color: black;
                text-decoration: none;
                font-weight: bold;
                border-radius: 8px;
                transition: 0.3s;
            }
            .btn:hover {
                background: #ff00c8;
                color: white;
            }
        </style>
    </head>
    <body>
        <h1>TechZone</h1>
        <p>Sistema de Inventario Tecnológico</p>
        <p>Controla, gestiona y supervisa tus productos en tiempo real.</p>
        <a class="btn" href="/item/LAPTOP123">Ver Producto Demo</a>
    </body>
    </html>
    '''

# Ruta dinámica
@app.route('/item/<codigo>')
def item(codigo):
    return f'''
    <html>
    <head>
        <title>Detalle del Producto</title>
        <style>
            body {{
                background-color: #121212;
                color: #00f7ff;
                font-family: Arial;
                text-align: center;
                padding-top: 120px;
            }}
            h2 {{
                font-size: 35px;
            }}
            p {{
                font-size: 20px;
                color: white;
            }}
        </style>
    </head>
    <body>
        <h2>Producto Consultado</h2>
        <p>Código: {codigo}</p>
        <p>Estado: Disponible en inventario</p>
        <p>TechZone mantiene tu control actualizado.</p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
