# Mini ERP sistem django

Bu project django ile yazilib, ders ucun final kimi. mini erp kimi isleyir, mehsul, musteriler, sifarisler falan elave edirik. front sade bootstrap, back django models. 

## nece qurasdirmaq olar
- evvelce virtual env acmaq lazim
- sonra requirements.txt-daki paketleri qurasdirmaq lazim
- sonra
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
- sonra bazani migrate elemek:
python manage.py migrate
- istesen admin user yarada bilersen:
python manage.py createsuperuser
- server start:
python manage.py runserver
## esas url adresleri
- `/mehsullar/`  -> mehsul siyahisi (elave, duzelt, sil)
- `/musteriler/` -> musteriler
- `/sifarisler/` -> sifarisler
- `/api/` -> rest api
- `/api/schema/` -> openapi json/yaml schema (burdan swagger export eledim)
- `/api/docs/` -> swagger (eger acilmasa /api/redoc/ acmaq olar)

## api 
burda product, customer, order ucun crud var. order icinde order itemler gelir. pagination, search, ordering qoymusam. swagger export docs_info/swagger_export.yaml kimi saxlamisam. 

## excel
product siyahisinda excel export/import var. numune fayl docs_info/products_sample.xlsx . 

## testler
pytest ile bir test yazilib (order paid olanda stock azalir). run:
pytest -q
neticesi docs_info/test_results.txt faylinda saxlamisam. 

## erd
draw.io da olunub, docs_info/ERD.png icindedir: 
- customer 1-* order
- order 1-* orderitem
- product 1-* orderitem
