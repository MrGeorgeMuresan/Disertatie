from package import db, login_manager
from flask_login import UserMixin

# Define the association tables
reteta_allergen_link = db.Table('reteta_allergen_link',
    db.Column('reteta_id', db.Integer, db.ForeignKey('reteta.id'), primary_key=True),
    db.Column('alergeni_id', db.Integer, db.ForeignKey('alergeni.id'), primary_key=True))

reteta_extra_link = db.Table('reteta_extra_link',
    db.Column('reteta_id', db.Integer, db.ForeignKey('reteta.id'), primary_key=True),
    db.Column('extra_id', db.Integer, db.ForeignKey('extra.id'), primary_key=True))

@login_manager.user_loader
def load_user(user_id):
    return Firma.query.get(int(user_id))

class Firma(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nume_firma = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    oras_judet = db.Column(db.String(60), nullable=False)
    link = db.Column(db.String(60), nullable=False)
    password = db.Column(db.String(60), nullable=False)
    baseDirU = db.Column(db.String(520), nullable=True, unique=True)
    retete = db.relationship('Reteta', backref='author', lazy=True)
    categories = db.relationship('Category', backref='bruda', lazy=True)
    def __repr__(self):
        return f"{self.id}. Firma: {self.nume_firma}, email: {self.email}, Locatie: {self.oras_judet}, Link: {self.link}, Retete: {self.retete}, Parola: {self.password}, DirSalvat: {self.baseDirU}\n"

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nume_categorie = db.Column(db.String(120), nullable=False)
    firma_id = db.Column(db.Integer, db.ForeignKey('firma.id'), nullable=False)
    subcategories = db.relationship('SubCategory', backref='category', lazy=True)

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.nume_categorie}', firma_id={self.firma_id})>\n"

class SubCategory(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    nume_subcategorie = db.Column(db.String(120), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    retete = db.relationship('Reteta', backref='subcategory', lazy=True)
    def __repr__(self):
        return f"<SubCategory(id={self.id}, name='{self.nume_subcategorie}', category_id={self.category_id})>\n"

class Reteta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nume_preparat = db.Column(db.String(120), nullable=False)
    nume_fisier = db.Column(db.String(120), nullable=True, unique=False)
    descriere_produs = db.Column(db.String(120))
    gramaj = db.Column(db.Integer)
    kcal = db.Column(db.Integer)
    pret = db.Column(db.Integer)
    declaratie_nutritionala = db.Column(db.String(360))
    
    user_id = db.Column(db.Integer, db.ForeignKey('firma.id'), nullable=False)
    subcategory_id = db.Column(db.Integer, db.ForeignKey('sub_category.id'), nullable=False)
    alergen = db.relationship('Alergeni', secondary=reteta_allergen_link, back_populates='retete')
    extras = db.relationship('Extra', secondary=reteta_extra_link, back_populates='retete')
    
    def __repr__(self):
        alergeni = ', '.join([alergen.nume_alergen for alergen in self.alergen]) if self.alergen else 'None'
        extras = ', '.join([extra.nume_extra for extra in self.extras]) if self.extras else 'None'
        category = self.subcategory.category if self.subcategory else None
        return (f"Reteta(id={self.id}, "
                f"nume_preparat='{self.nume_preparat}', "
                f"category='{self.subcategory.nume_subcategorie if self.subcategory else 'None'}',"
                f"category='{category.nume_categorie if category else 'None'}', "
                f"nume_fisier='{self.nume_fisier}', "
                f"descriere_produs='{self.descriere_produs}', "
                f"gramaj={self.gramaj}, "
                f"kcal={self.kcal}, "
                f"pret={self.pret}, "
                f"declaratie_nutritionala='{self.declaratie_nutritionala}', "
                f"user_id={self.user_id}, "
                f"alergeni='{alergeni}', "
                f"extras='{extras}')\n")
    
class Alergeni(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nume_alergen = db.Column(db.String(50), nullable=False)
    retete = db.relationship('Reteta', secondary=reteta_allergen_link, back_populates='alergen')

    def __repr__(self):
        return f"{self.id}. {self.nume_alergen}"

class Extra(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nume_extra = db.Column(db.String(50), nullable=False)
    retete = db.relationship('Reteta', secondary=reteta_extra_link, back_populates='extras')
    def __repr__(self):
        return f"{self.id}. {self.nume_extra}"
    

## TODO: ADAUGA VALIDARI SI ERORI LA FIECARE!! NU UITA SA BAGI ERORILE SI IN FISIERELE HTML!