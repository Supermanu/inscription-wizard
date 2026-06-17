Ce wizzard d'inscription s'intègre dans l'application **HappySchool** elle-même.

Le code se compose de **3 modules spécifique** à installer sur un environnement **Linux**.

Voici la procédure à suivre pour l'installer et le faire tourner en local.

> [!WARNING]
> **Attention :** Ne jamais commiter les modifications nécessaires à faire tourner l'application en local, afin de ne pas casser la production !!

# Installation de HappySchool en local
* Récupération du **code source** sur GitHub avec `git clone https://github.com/ISLNamur/happyschool` pour récupérer le module principal `../happyschool`
* **Tweakings** à appliqeur *en local uniquement* :
    * renommer `happyschool/happyschool/settings-example.py` en `settings.py`
    * créer un fichier `.dockerignore` et y mettre : `.venv` et `node_modules`
    * Empêcher le build d'écraser le .venv qu'il vient de créer en modifiant docker-compose.yml en ajoutant `- /opt/happyschool/.venv dans django > volumes` (c'est déjà configuré pour node_modules)
    * En cas d'erreur `django.db.utils.NotSupportedError: PostgreSQL 14 or later is required (found 12.22).` (docker exige une version minimale de PostgressSQL) : modifier `happyschool/docker/postgres/Dockerfile` en changeant la version de postgress de `12` -> `14`.
* Pour **builder** le container : `docker compose build`. Cela va télécharger et installer Python, Django, Celery, Redis (BD) et tout configurer.
* Pour **lancer** le container avec docker compose up. 
* *Test de la console Django* sur http://localhost:8000/admin/  (utiliser les credentials admin/admin)
* Pour lancer **vite** : `docker compose exec django bash`, puis `/root/.local/bin/uv run npm run dev -- --host 0.0.0.0 --port 5173`
* *Test du serveur vite* sur http://localhost:5173/ (une image Django + Vite apparait)
* *Test du front* sur http://localhost:8000/auth/ (une page avec un formulaire pour se connecter apparaît, ou l'application)

# Importation du module d'inscription en local
* Récupération du **code source** sur GitHub avec `git clone https://github.com/Supermanu/inscription` pour récupérer un nouveau module `../happyschool/inscription`
* (A vérifier) Il faut **informer Django** qu'il y a une **nouvelle application** installée en modifiant le fichier `/happyschool/happyschool/settings.py` en ajoutant dans `INSTALLED_APPS` l'entrée `inscription` (le nom est mentionné dans `views.py`) et en ajoutant `SUBSCRIBE_URL = "http://localhost:8001"` .
Ou plutôt `SUBSCRIBE_URL = os.getenv("SUBSCRIBE_URL", "http://localhost:8001")` et `SUBSCRIBE_TOKEN = os.getenv("SUBSCRIBE_TOKEN", "")`
* Pour **stopper** le serveur : `docker compose down -v`.
* Pour **redémarrer** le serveur (`-d` pour être en mode détaché, `--build` pour refaire le build) : `docker compose up -d --build`.
* *Test du module d'inscription* dans http://localhost:8000/inscription/#/

# Importation du wizzard d'inscription en local
* Récupération du **code source** sur GitHub avec `git clone https://github.com/Supermanu/inscription` pour récupérer un nouveau module `../inscription` (NB: Ce module est complètement indépendant de celui de HappySchool, il peut être localisé à n'importe quel endroit du disque).
* Si uv n'est pas reconnu : l'installer avec `curl -LsSf https://astral.sh/uv/install.sh | sh`, puis `export PATH="$HOME/.local/bin:$PATH"` pour insérer la commande `uv` sur le path et `uv --version` pour tester.
* Faire `uv sync` .
* Téléchargement de toutes les **dépendances** du projet avec `npm install` . 
* En cas d'utilisation de python >= 3.12 : installer la **librairie deprecated mais nécessaire** `distutils` avec `uv pip install setuptools` .
* *Optionnel* : modification de la **DB** utilisée dans le flux :
    * Normallement la structure de la DB est correcte dans la branche, elle peut être rechargée avec `uv run ./manage.py migrate` .
    * les données contenues dans la DB peuvent être recréées avec `uv run ./manage.py loaddata subscribe.json` .
* Dans **2 shell différents** : 
    * Pour activer un **observateur de modifications** de fichiers pour recompiler automatiquement avec `NODE_OPTIONS=--openssl-legacy-provider ./node_modules/.bin/webpack --config webpack.dev.js --watch`
    * Pour **lancer** le serveur avec `uv run ./manage.py runserver 0.0.0.0:8001` .
* Le module est disponible sur : http://0.0.0.0:8001/ :

# Lien entre les modules
Lorsque l'on clique sur le bouton "Formulaire inscription", on est **redirigé vers le wizzard de production** https://inscription.idbbxl.com/subscribe/?from_user= et pas l'application locale... Il faut donc configurer le lien correctement en local.
* Pour **donner l'accès** au module principal vers le module d'inscription, en ajoutant dans `docker-compose.yml` > services > django un host supplémentaire avec `extra_hosts:` , puis `- "host.docker.internal:host-gateway"` .
* Pour **créer un token** pouvant être utilisé pour accéder au web module inscription à partir du Django de HappySchool, il faut lancer un shell avec `uv run python manage.py shell`, puis exécuter :
```
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
Token.objects.all()
```
* Modifier `docker-compose.yml` pour ajouter **2 variables** nécessaires au module d'inscription dans django > environment : `SUBSCRIBE_URL: http://host.docker.internal:8001` (indique quel service appeler) et `SUBSCRIBE_TOKEN: 3f87...0ecb` (indique avec quel token se connecter)
* Modifier `settings.py` en ajoutant les **constantes** `SUBSCRIBE_URL = os.getenv("SUBSCRIBE_URL", "http://localhost:8001")` et `SUBSCRIBE_TOKEN = os.getenv("SUBSCRIBE_TOKEN", "3f87...0ecb")`

Cliquer sur le 'bouton' Inscriptions devrait maintenant diriger vers le **wizzard déployé localement** et plus celui de Production.
