from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

import os

basedir = os.path.abspath(os.path.dirname(__file__))
abs_path = os.path.abspath('package')
app = Flask(__name__)#, instance_path=abs_path, instance_relative_config=True)
app.config['SECRET_KEY'] = '6482370651214990'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['OPENAI_API_KEY'] = ''
app.config['BASE_PROJECT_DIR'] = os.path.abspath(os.path.dirname(__file__))
app.config['BASE_USER_DIR'] = os.path.join(app.config['BASE_PROJECT_DIR'], 'User Data')

app.config['CATEGORII'] = ['Meniu Bar', 'Meniu Restaurant', 'Meniu Vinuri', 'Deserturi' ,'Bucătărie Asiatică', 'Meniu Sushi', 'Meniu Terasă', 'Extra']
app.config['LISTA_ALERGENI'] = ['Gluten', 'Crustacee', 'Oua', 'Peste',
                                'Arahide', 'Soia', 'Lapte', 'Fructe cu coaja lemnoasa',
                                'Telina', 'Mustar', 'Susan', 'Dioxid de sulf',
                                'Lupin', 'Moluste']
app.config['EXTRA_OPTIUNI'] = ['Nou', 'Vegetarian', 'Vegan', 'Picant', 'Contine ingredient(e) dezghetate']
app.config['ALTE_PROPRIETATI_PRODUS'] = ['Nou', 'Vegetarian', 'Vegan', 'Picant',
                                         'Contine ingredient(e) dezghetate']
app.config['EXTRA_CULORI'] = ['#ffa622', '#7ac943', '#007aff']     #Portocaliu, Verde, Albastru

#!! Editeaza instance_pathul mai tarziu ms !!##
allowed_extensions = {'jpg', 'png'}
db = SQLAlchemy(app)
bcrypt = Bcrypt()
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'



from package import routes