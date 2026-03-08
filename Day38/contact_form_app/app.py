"""
DESAFIO
1. Agregar campo de numero de telefono con validacion
2. guardar el envio del formulario en archivo csv
3. agregar confirmacion por email despues de envio
"""

from flask import Flask, render_template, request, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email

app = Flask(__name__)
app.secret_key = 'your_secret_key'

#contact form class
class ContactForm(FlaskForm):
	name = StringField('Name', validators=[DataRequired()])
	email = StringField('Email', validators=[DataRequired(), Email()])
	message = TextAreaField('Message', validators=[DataRequired()])
	submit = SubmitField('Submit')

# route for contact form
@app.route('/', methods=['GET', 'POST'])
def contact():
	form = ContactForm() # fabrica formulario basado en el "plano" de la clase ContactForm
	if form.validate_on_submit(): # ¿el usuario presionó "enviar" (post)? ¿si lo ha presionado, cumple?
		flash(f"Thank you, {form.name.data}! Your message has been sent.", "success") #con flash creo un mensaje
		return redirect(url_for('success')) # redirige al usuario a la misma pagina (evita recargar f5)
	return render_template('contact.html', form=form) # se ejecuta si es primera vez o si se ha cometido un error

#success page
@app.route('/success')
def success():
	return render_template('success.html')

if __name__ == '__main__':
	app.run(debug=True)