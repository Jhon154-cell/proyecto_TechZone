from flask import Flask

app = Flask(__name__)

# Ruta principal
@app.route('/')
def inicio():
    return """
    <h1>TechZone - Sistema de Inventario Tecnológico</h1>
    <p>Bienvenido al sistema de gestión de productos tecnológicos.</p>
    <p>Utilice la ruta /item/CODIGO para consultar un producto.</p>
    """

# Ruta dinámica
@app.route('/item/<codigo>')
def item(codigo):
    return f"""
    <h2>Producto consultado</h2>
    <p>Código: {codigo}</p>
    <p>Estado: Disponible en inventario</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
