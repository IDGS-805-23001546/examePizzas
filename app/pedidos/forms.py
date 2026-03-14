from flask_wtf import FlaskForm
from wtforms import StringField, RadioField, IntegerField, SubmitField, DateField, SelectMultipleField, widgets
from wtforms.validators import DataRequired, NumberRange

class PedidoForm(FlaskForm):
    nombre = StringField('Nombre completo', validators=[DataRequired()])
    direccion = StringField('Dirección', validators=[DataRequired()])
    telefono = StringField('Teléfono', validators=[DataRequired()])
    fecha = DateField('Fecha de compra', validators=[DataRequired()])

    tamano = RadioField('Tamaño Pizza', choices=[
        ('Chica', 'Chica $40'),
        ('Mediana', 'Mediana $80'),
        ('Grande', 'Grande $120')
    ], validators=[DataRequired()])

    ingredientes = SelectMultipleField('Ingredientes', choices=[
        ('Jamon', 'Jamón $10'),
        ('Pina', 'Piña $10'),
        ('Champinones', 'Champiñones $10')
    ], option_widget=widgets.CheckboxInput(),
       widget=widgets.ListWidget(prefix_label=False))

    num_pizzas = IntegerField('Núm. de Pizzas', validators=[DataRequired(), NumberRange(min=1)])
    agregar = SubmitField('Agregar')
    terminar = SubmitField('Terminar')
    quitar = SubmitField('Quitar')