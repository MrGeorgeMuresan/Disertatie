from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from flask_login import current_user
from flask import flash
from wtforms import StringField, SubmitField, PasswordField, IntegerField, TextAreaField, BooleanField, HiddenField
from wtforms.validators import DataRequired, Length, ValidationError, EqualTo, Email

from package import app
from package.models import Firma

class RegisterForm(FlaskForm):
    email = StringField("Email", validators=[Email()])
    nume_firma = StringField("Numele Firmei", validators=[DataRequired()])
    oras = StringField("Oras", validators=[DataRequired()])
    link = StringField("Link")
    password = PasswordField('Parola', validators=[DataRequired()])
    submit = SubmitField("Submit")


    #Validari
    def validate_email(self, email):
        print("DIn Validate: "+email.data)
        get_email = Firma.query.filter_by(email=email.data).first()
        if get_email:
            raise ValidationError("Acest email a fost folosit!")      

    def validate_nume_firma(self, nume_firma):
        get_nume = Firma.query.filter_by(nume_firma=nume_firma.data).first()
        if get_nume:
            raise ValidationError("Acel nume exista deja!")

    def validate_link(self, link):
        get_link = Firma.query.filter_by(link=link.data).first()
        if get_link:
            print("Link!")
            raise ValidationError("Acel Link e folosit deja!")
        
class LoginForm(FlaskForm):
    email = StringField('Email', validators = [DataRequired(), Email()])
    password = PasswordField('Password', validators = [DataRequired()])
    submit = SubmitField('Login')


class CategoryForm(FlaskForm):
    nume_subCategorie = StringField("Nume SubCategorie", validators=[DataRequired()])
    descriere = StringField("Descriere", validators=[])
    locals().update({option: BooleanField(option) for option in app.config['CATEGORII']})

    adauga = SubmitField('Adauga')
    #Validari
    def validate_nume_subCategorie(self, nume_subCategorie):
        for x in current_user.categories:
            for y in x.subcategories:
                if nume_subCategorie.data in y.nume_subcategorie:
                    flash(f'Subcategoria: "{nume_subCategorie.data}" exista deja', 'danger')
                    raise ValidationError()
                
class EditRetetaForm(FlaskForm):
    nume_preparat = StringField("Nume Preparat", validators=[])
    descriere_produs = TextAreaField('Descriere Produs Finit')
    gramaj = IntegerField("Gramaj")
    kcal = IntegerField("Kcal (per 100g)")    
    pret = IntegerField('Pret')
    declaratie_nutritionala = TextAreaField('Declaratie Nutritionala (per 100g)')    
    locals().update({option: BooleanField(option) for option in app.config['LISTA_ALERGENI']})
    locals().update({option: BooleanField(option) for option in app.config['ALTE_PROPRIETATI_PRODUS']})
    
    mdfcSubmit = SubmitField("Modifica Reteta")

class RetetaForm(FlaskForm):
    file = FileField(validators=[FileAllowed('jpg', 'png')])
    action_value = HiddenField()
    category_name = HiddenField()
    nume_preparat = StringField("Nume Preparat", validators=[DataRequired(), Length(min=1)])
    descriere_produs = TextAreaField('Descriere Produs Finit', validators=[DataRequired()])
    gramaj = IntegerField("Gramaj", validators=[DataRequired()])
    kcal = IntegerField("Kcal (per 100g)")    
    pret = IntegerField('Pret', validators=[DataRequired()])
    declaratie_nutritionala = TextAreaField('Declaratie Nutritionala (per 100g)')    
    locals().update({option: BooleanField(option) for option in app.config['LISTA_ALERGENI']})
    locals().update({option: BooleanField(option) for option in app.config['ALTE_PROPRIETATI_PRODUS']})
    
    btnSubmit = SubmitField("Adauga Reteta")
    chatgpt = SubmitField("Intreaba pe CHAT")

    def validate_nume_preparat(self, nume_preparat):
        for x in current_user.retete:
            if nume_preparat.data in x.nume_preparat:
                flash(f'Produsul "{nume_preparat.data}" exista deja', 'danger')
                raise ValidationError()

#TODO: 2FA pt EMAIL
#TODO: Corecteaza live textul introdus pt link!
#TODO: NU UITA SA VALIDEZI !!!!!!! SI ERROR CHECK ;;; Adauga sa afiseze erorile pt CategoryForm si RetetaForm direct in popup fara sa mai reseteze pagina
