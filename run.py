from flask import redirect, url_for
from app import create_app, db
from app.models import Pizza

app = create_app()

@app.route('/')
def home():
    return redirect(url_for('pedidos.index'))

with app.app_context():
    if Pizza.query.count() == 0:
        pizzas = [
            Pizza(tamano='Chica', ingredientes='Sin ingredientes', precio=40),
            Pizza(tamano='Mediana', ingredientes='Sin ingredientes', precio=80),
            Pizza(tamano='Grande', ingredientes='Sin ingredientes', precio=120),
        ]
        db.session.add_all(pizzas)
        db.session.commit()
        print("Pizzas base insertadas")

if __name__ == '__main__':
    app.run(debug=True)