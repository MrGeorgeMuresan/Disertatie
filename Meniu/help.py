from package import app, db
from package.routes import user_setup
from package.models import Firma, Reteta, Alergeni, Extra, Category

def display_firma_data(firma_id):
    firma = Firma.query.get(firma_id)
    if not firma:
        print(f"No Firma found with ID: {firma_id}")
        return

    # Print the firma data using the __repr__ method defined in the Firma model
    print(f"Firma: {firma}")

    if firma.categories:
        for category in firma.categories:
            print(f"  Category: {category}")

            if category.subcategories:
                for subcategory in category.subcategories:
                    print(f"    SubCategory: {subcategory}")

                    if subcategory.retete:
                        for reteta in subcategory.retete:
                            print(f"      Reteta: {reteta}")

                            if reteta.alergen:
                                for alergen in reteta.alergen:
                                    print(f"        Alergen: {alergen}")

                            if reteta.extras:
                                for extra in reteta.extras:
                                    print(f"        Extra: {extra}")
                    else:
                        print("      No recipes in this subcategory.")
            else:
                print("    No subcategories in this category.")
    else:
        print("  No categories associated with this firma.")

def check_db():
    firma = Firma.query.all()
    print(firma)



def reset_db():
    extra = []
    alerg = []
#    db.drop_all()
    print("Resetat")

#    db.create_all()
    print("Recreat")
    for name in app.config['LISTA_ALERGENI']:
        x = Alergeni(nume_alergen = name)
        extra.append(x)
        db.session.add(x)
    
    for y in app.config['EXTRA_OPTIUNI']:
        z = Extra(nume_extra=y)
        alerg.append(z)
        db.session.add(z)
        
#    set_me_up = user_setup(1)
#    frm = Firma(nume_firma="Iozefini", email="refe@gmail.com",
#                oras_judet="fdsfs", link="fsdf",password="fds")
##    set_me_up = user_setup(1)
#    frm.baseDirU = set_me_up[0]
#    db.session.add(frm)
    db.session.commit()
'''    ret = Reteta(nume_preparat="Branza", descriere_produs="fsd",
                 gramaj=1231, kcal=1231,pret=21421,
                 declaratie_nutritionala="fsdf")
    ret.alergen.extend(alerg)
    ret.extras.extend(extra)
    db.session.add(ret)
    db.session.commit()
'''

#reset_db()