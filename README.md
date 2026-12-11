# NEXA VIDEO GENERATOR
Propriétaire : Muslim Black Hats. Bot Telegram piloté par Agnes AI.

## Déploiement Deplexo (Web Service)
- Runtime : Python 3.11
- Build command : `pip install -r requirements.txt`
- Start command : `uvicorn nexa.api.app:app --host 0.0.0.0 --port ${PORT:-8000}`
- Variables secrètes à ajouter : `TELEGRAM_BOT_TOKEN` et `ADMIN_ID` uniquement.
- Aucun webhook, URL publique, secret webhook ou base externe requis : le bot utilise Telegram Long Polling et SQLite locale.

La clé de chiffrement Agnes est créée automatiquement dans `data/.nexa_fernet.key`. Les clés Agnes s'ajoutent depuis le menu administrateur Telegram. Conserver le stockage `data/` persistant entre redéploiements ; sinon la base et la clé locale peuvent être perdues.

## Démarrage
`uvicorn nexa.api.app:app --host 0.0.0.0 --port 8000`

Routes de contrôle : `/` et `/health`. Le bot démarre avec le service et utilise le polling Telegram.

## Limites à connaître
Ce paquet est une base de bot/API avec commandes d'administration Telegram. Il ne contient pas encore un véritable tableau de bord web administrateur complet. Les intégrations de paiement et de publication sociale sont des points d'extension et ne sont pas activées. Le flux Agnes doit être validé avec une clé API réelle avant mise en production.
