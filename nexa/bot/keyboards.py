from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def user_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎬 Créer une vidéo", callback_data="user:generate")],
        [InlineKeyboardButton("💳 Mes crédits", callback_data="user:credits"),
         InlineKeyboardButton("ℹ️ Aide", callback_data="user:help")],
    ])

def admin_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📊 Statistiques", callback_data="admin:stats")],
        [InlineKeyboardButton("🔑 Ajouter clé Agnes", callback_data="admin:addkey"),
         InlineKeyboardButton("🗝 Clés", callback_data="admin:keys")],
        [InlineKeyboardButton("📣 Diffusion", callback_data="admin:broadcast")],
        [InlineKeyboardButton("📢 Canal", callback_data="admin:channel"),
         InlineKeyboardButton("👥 Groupe", callback_data="admin:group")],
        [InlineKeyboardButton("✍️ Accueil", callback_data="admin:welcome"),
         InlineKeyboardButton("➕ Crédits", callback_data="admin:credits")],
        [InlineKeyboardButton("👤 Utilisateurs", callback_data="admin:users")],
        [InlineKeyboardButton("👥 Menu utilisateur", callback_data="user:home")],
    ])
