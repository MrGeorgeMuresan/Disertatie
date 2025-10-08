from package import app, bcrypt, allowed_extensions, db
from flask import render_template, url_for, flash, redirect, request, session, send_file
from flask_login import login_user, current_user, logout_user, login_required
from package.models import Firma, Reteta, Alergeni, Extra, Category, SubCategory
from werkzeug.utils import secure_filename
from sqlalchemy.orm import joinedload
from package.forms import RetetaForm, RegisterForm, LoginForm, CategoryForm, EditRetetaForm

import secrets
import os
import sys
import random


def user_setup(user_name):
    user_folder = os.path.join(app.config['BASE_USER_DIR'], str(user_name))
    imagini_folder = os.path.join(user_folder, "Imagini")
    if not os.path.exists(user_folder) and not os.path.exists(imagini_folder):
        os.makedirs(user_folder)
        os.makedirs(imagini_folder)

    return user_folder


@app.route("/", methods=['GET'])
def basic():
    return redirect(url_for('register'))

@app.route("/images/<filename>", methods=['GET'])
def serve_image(filename):
    return send_file(filename)

@app.route("/<link_firma>")
def show_meniu(link_firma):
    #recipes = Reteta.query.options(
    #db.joinedload(Reteta.subcategory).joinedload(SubCategory.category).joinedload(Category.firma)
#).all()
    print(link_firma)
    get_firma = Firma.query.filter_by(link=link_firma).first()
    retete = Reteta.query.filter_by(author=get_firma).first()

    if retete:
        return render_template("meniuTemplate.html", firma=get_firma)
    else:
        return "Nu are nicio reteta" #Schimba asta inainte de productie

@app.route('/home', methods=['GET', 'POST'])
def home():
    firma = Firma.query.filter_by(link="zanelor").first()
    return render_template('meniuTemplate.html', firma=firma)

@app.route("/register", methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('reteta_noua'))
    form = RegisterForm()
    if form.validate_on_submit():
        data = [random.randint(1, 100), form.email.data, 
        form.nume_firma.data, form.oras.data, 
        form.link.data, bcrypt.generate_password_hash(form.password.data).decode('utf-8')]
        print(data)
        
        firma_noua = Firma(nume_firma=data[2], email=data[1], oras_judet=data[3],
                        link=data[4], password=data[5])
        make_me_new = user_setup(data[2])
        firma_noua.baseDirU = make_me_new
        db.session.add(firma_noua)
        db.session.commit()
        flash("Am inregistrat contul cu succes!", 'success')
        return redirect(url_for('login'))

    return render_template("register.html", form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('reteta_noua'))
    form = LoginForm()
    if form.validate_on_submit():
        user = Firma.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=False)
            return redirect(url_for('add_category'))
        else:
            flash('Emailul sau Parola sunt Incorecte!', 'danger')
           
    return render_template("login.html", form=form)



@app.route('/add-category', methods=['GET', 'POST'])
@login_required
def add_category():

    form = CategoryForm()
    form_RETETA = RetetaForm()
    edit_formReteta = EditRetetaForm()
    for file_key in request.files:
        file = request.files[file_key]
        if file:
            random_hex = secrets.token_hex(8)
            secure_it = secure_filename(file.filename)
            _m, f_ext = os.path.splitext(secure_it)

            f_name = random_hex+f_ext 
            path = os.path.join(app.config['BASE_USER_DIR'], current_user.nume_firma, 'Imagini',f_name)
            session['filename'] = str(path)
            file.save(path)

    if form.validate_on_submit():
        selected_categori = [option for option in app.config['CATEGORII'] if getattr(form, option).data] #ASTA E UN DICTIONAR
        categorii_active = [category.nume_categorie for category in current_user.categories]
        data = [form.nume_subCategorie.data,
                form.descriere.data]
        print("Data: "+data[0] + data[1]+ " Selected Category: "+ selected_categori[0])
        if selected_categori[0] not in categorii_active:
            #try/catch block 
            cat = Category(nume_categorie = selected_categori[0], firma_id = current_user.id)
            db.session.add(cat)
            db.session.flush()

            sub = SubCategory(nume_subcategorie=data[0], category_id=cat.id)
            db.session.add(sub)

            db.session.commit()
            flash('A functionat!', 'success')
            return redirect(url_for('add_category'))
        else:
            sub = SubCategory(nume_subcategorie=data[0], 
                              category_id = Category.query.filter_by(nume_categorie=selected_categori[0], firma_id=current_user.id).first().id)
            db.session.add(sub)
            db.session.commit()

            flash('A functionat!', 'success')
            return redirect(url_for('add_category'))


        
    elif form_RETETA.validate_on_submit():

        selected_allergens = [option for option in app.config['LISTA_ALERGENI'] if getattr(form_RETETA, option).data] #ASTA E UN DICTIONAR
        selected_extra_optiuni = [option for option in app.config['EXTRA_OPTIUNI'] if getattr(form_RETETA, option).data]
        alergeni_final = []
        extra_final = []
        print("Filename " + str(session.get('filename', 0))) 
        print(form_RETETA.category_name.data)
        data = [random.randint(1, 100), form_RETETA.nume_preparat.data,
                form_RETETA.descriere_produs.data, form_RETETA.gramaj.data,
                form_RETETA.kcal.data, form_RETETA.pret.data, 
                form_RETETA.declaratie_nutritionala.data, str(session.get('filename', 0)),
                form_RETETA.action_value.data, form_RETETA.category_name.data]
        
        subcategory = (SubCategory.query
                    .join(Category)
                    .join(Firma)
                    .filter(Firma.id == current_user.id)
                    .filter(Category.nume_categorie == data[9])
                    .filter(SubCategory.nume_subcategorie == data[8])
                    .first())
        print(subcategory)
        reteta_noua = Reteta(nume_preparat = data[1],
                             nume_fisier=session.get('filename', 0),
                             descriere_produs = data[2],
                             gramaj=data[3],
                             kcal=data[4],
                             pret=data[5], 
                             declaratie_nutritionala=data[6],
                             subcategory_id=subcategory.id,
                             author=current_user)
        if len(selected_allergens) > 0:
            for name in selected_allergens:
                alergen = Alergeni.query.filter_by(nume_alergen=name).first()
                alergeni_final.append(alergen)
            print(alergeni_final)
            reteta_noua.alergen.extend(alergeni_final)
        if len(selected_extra_optiuni) > 0:
            for name in selected_extra_optiuni:
                extra = Extra.query.filter_by(nume_extra = name).first()
                extra_final.append(extra)
            print(extra_final)
            reteta_noua.extras.extend(extra_final)
        db.session.add(reteta_noua)
        db.session.commit()
        session['filename'] = ""
        flash("A functionat!", 'success')
        if form_RETETA.chatgpt.data:
            print("ChatGPT")
    elif edit_formReteta.validate_on_submit():
        return "Merge"

    else:
        print("Form: ")
        print(form.errors)
        print("form_RETETA: ")
        print(form_RETETA.errors)
    return render_template('addCategory.html', form=form, form_RETETA=form_RETETA, form_EDIT = edit_formReteta,  
                           LISTA_ALERGENI=app.config['LISTA_ALERGENI'], LISTA_EXTRA = app.config['EXTRA_OPTIUNI'],
                           LISTA_CULORI=app.config['EXTRA_CULORI'],
                           CATEGORII=app.config['CATEGORII'])


@app.route('/retetaNoua', methods=['GET', 'POST'])
@login_required
def reteta_noua():
    return redirect(url_for('add_category'))


@app.route("/logout", methods=['GET'])
def logout():
    logout_user()
    return redirect(url_for('home'))

'''
Design: Carte; bagata ca in siteu de pe shadow
Logica: Baza de date --done; form--done; login -- done ; register????--done; imagine; chatgpt API
TODO: pt retetaNoua butoane cu alergeni selectabile; filtrare activa in JavaScript
la fiecare input
TODO: Schimba sa valideze linkul si sa /meniu/link redirectioneze.... intelegi tu
TODO: Foloseste Flask - Session/Security pentru protectie sporita?? 
'''
#POTI FOLOSI PAGINATE CA SA ORDONEZI CATE X POSTARI PE FIECARE PAGINA!!!!!