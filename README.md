
```markdown
# 🚀 WorkTrack API - Guide d’onboarding développeur

Bienvenue dans le projet **WorkTrack** !  
Ce guide explique comment cloner, configurer et lancer l’API, ainsi que les bonnes pratiques pour contribuer efficacement.

---

## 📂 Prérequis
Avant de commencer, assurez-vous d’avoir installé :
- [Git](https://git-scm.com/)
- [Docker](https://www.docker.com/) et [Docker Compose](https://docs.docker.com/compose/)
- [Make](https://www.gnu.org/software/make/) (pour automatiser les commandes)
- Python 3.11+ (si vous voulez lancer l’API en local sans Docker)

---

## 🔧 Installation

### 1. Cloner le projet
```bash
git clone https://github.com/your-org/worktrack.git
cd worktrack
```

### 2. Configurer les variables d’environnement
Créez un fichier `.env` à la racine du projet :
```env
DATABASE_URL=postgresql://user:password@db:5432/worktrack
SECRET_KEY=your_secret_key
DEBUG=True
```

### 3. Lancer les services
```bash
make build
make up
```

L’API sera disponible sur :  
👉 `http://localhost:8000`

---

## 🗂️ Commandes utiles (Makefile)

- **Démarrer les services** : `make up`
- **Arrêter les services** : `make down`
- **Rebuild complet** : `make restart`
- **Créer une migration** : `make makemigrations`
- **Appliquer les migrations** : `make migrate`
- **Réinitialiser la base** : `make reset-db`
- **Lancer les tests** : `make test`
- **Lint du code** : `make lint`
- **Voir les logs** : `make logs`
- **Entrer dans le conteneur API** : `make shell`
- **Nettoyer tout** : `make clean`

---

## 📊 Architecture

- **Backend** : FastAPI (Python)
- **Base de données** : PostgreSQL
- **Stockage fichiers** : S3/MinIO
- **Proxy & SSL** : Traefik
- **Conteneurisation** : Docker Compose
- **CI/CD** : GitHub Actions

---

## 🧪 Tests

Les tests sont écrits avec **pytest**.  
Pour les lancer :
```bash
make test
```

---

## 👥 Contribution

1. Créez une branche à partir de `main` :
   ```bash
   git checkout -b feature/nom-de-votre-feature
   ```
2. Développez votre fonctionnalité.
3. Vérifiez le style et les tests :
   ```bash
   make lint
   make test
   ```
4. Poussez votre branche et ouvrez une **Pull Request**.

---

## 📌 Bonnes pratiques
- Respecter la structure du projet (modularité, séparation des services).
- Documenter chaque nouvelle fonctionnalité dans le code et le README.
- Utiliser des migrations pour toute modification de la base.
- Écrire des tests unitaires et d’intégration.
- Garder le code lisible et conforme aux standards PEP8.

---

## 📞 Support
En cas de problème :
- Vérifiez les logs avec `make logs`.
- Consultez la documentation FastAPI et PostgreSQL.
- Contactez l’équipe projet via Slack/Teams.

---

## ✅ Objectif
Ce guide permet à tout nouveau développeur de :
- Cloner et lancer WorkTrack en quelques minutes.
- Comprendre l’architecture et les outils.
- Contribuer efficacement avec des pratiques standardisées.
```

