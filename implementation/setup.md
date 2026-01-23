Sav kod potreban za izvođenje aplikacije nalazi se u /implementation/myproject direktoriju. Sve poktrebne migracije i ispunjavanje podataka testnim podacima su već napravljene. Testni podaci nalaze se u direktoriju /iso27001/management/commands/load_demo_data.py. Komanda load_demo_data već je izvršena pa pa je nema potrebe opet izvršavati.

1. Pozicionirajte se u direktorij /implementation/myproject sa naredbom:
cd /implementation/myproject

2. Prije pokretanja aplikacije potrebno je instalirati sve potrebne Python pakete navedene u requirements.txt.
Kreirajte i aktivirajte virtualno okruženje:
python -m venv venv

Ako ste na Windowsu:
venv\Scripts\activate

Ako ste na Linuxu:
source venv/bin/activate

Nakon kreiranja i pokretanja virtual environmenta potrebno je instalirati potrebne Python pakete

pip install -r requirements.txt

3. Pokrenite web server sa naredbom:
python manage.py runserver

4. Otvorite projekt na localhost adresi:
http://127.0.0.1:8000/

