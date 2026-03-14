from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
         'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']

class VentaDiaForm(FlaskForm):
    dia = StringField('Día de la semana', validators=[DataRequired()])
    buscar_dia = SubmitField('Buscar por día')

class VentaMesForm(FlaskForm):
    mes = StringField('Mes', validators=[DataRequired()])
    buscar_mes = SubmitField('Buscar por mes')