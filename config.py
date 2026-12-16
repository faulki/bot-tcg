# ---------------------------------------------------------------------------
# Configuration du bot — modifie les valeurs ici
# ---------------------------------------------------------------------------

# Nom attendu de l'événement (utilisé par bot.py, l'ancien bot d'inscription)
EVENT_TITLE = "[January 2027] OP Store Tournament Event"

# Mots-clés surveillés par surveille.py : un événement est signalé si son titre contient
# l'un d'eux (majuscules et espaces ignorés). Plusieurs variantes au cas où Bandai change
# le format du titre (ex : « [January 2027] … », « [Jan - Mar 2027] … », titre en français).
EVENT_KEYWORDS = ["January", "Janvier", "Jan-Mar", "Jan 2027"]

# Variantes d'autres régions à ignorer (ex : « [November 2026] OP Store Tournament Event (middle east) »)
EVENT_TITLE_EXCLUDE = ["middle east", "north america", "latin america", "oceania", "brazil", "asia",
                       "gamestop"]

# Boutique à laquelle s'inscrire
SHOP_NAME = "One Piece Official Shop Paris"

# Région à sélectionner dans le filtre
REGION = "Paris"

# Intervalle entre deux vérifications (en secondes). Un peu d'aléatoire est ajouté.
CHECK_INTERVAL = 120

# Détection « en coulisses » (surveille.py) : l'API permet de lire un événement par son
# numéro avant qu'il soit affiché sur l'accueil. Les numéros se suivent.
SCAN_INTERVAL = 600         # vérifie les nouveaux numéros toutes les 10 min
SCAN_START_ID = 9469        # point de départ au 1er lancement (dernier numéro au 14/12/2026)
SCAN_FORWARD_MISSES = 30    # s'arrête après 30 numéros vides d'affilée
SCAN_RECHECK_WINDOW = 150   # revérifie les trous parmi les 150 derniers numéros
# Numéros vérifiés à chaque passage, même anciens. Bandai crée les événements boutique OP
# longtemps à l'avance, à la suite : 8033 = oct-déc, 8034 = octobre, 8035 = novembre,
# 8036 = décembre. Le numéro de janvier 2027 n'est pas encore connu (mi-décembre 2026).
SCAN_EXTRA_IDS = []
# Le scan en coulisses voit les événements de tous les jeux et de tous les pays : on ne garde
# que One Piece (game_title_id 4 dans l'API), sinon « January » déclenche de fausses alertes
# (ex : « [January] Shop Battle -Standard- [TH] » d'autres jeux).
SCAN_GAME_TITLE_IDS = [4]

# Notifications push sur ton téléphone via https://ntfy.sh (gratuit, sans compte).
# 1. Installe l'app "ntfy" sur ton téléphone
# 2. Abonne-toi à un topic au nom unique et difficile à deviner, ex: "op-chatelet-k8x2q9"
# 3. Mets ce même nom dans config_local.py (fichier gardé sur ton PC, jamais publié sur GitHub).
#    Sur GitHub, il est dans le secret NTFY_TOPIC du dépôt.
try:
    import config_local as _local
except ImportError:
    _local = None
NTFY_TOPIC = getattr(_local, "NTFY_TOPIC", "")

# Notifications Telegram (plus fiables que ntfy sur iPhone) : voir README.
# Sur ce PC : dans config_local.py. Sur GitHub : secrets TELEGRAM_TOKEN et TELEGRAM_CHAT_ID.
TELEGRAM_TOKEN = getattr(_local, "TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = getattr(_local, "TELEGRAM_CHAT_ID", "")

# « Signe de vie » (surveille.py) : notification discrète sur le téléphone, même si rien
# n'est détecté, avec la liste des événements en ligne. En secondes ; 0 pour désactiver.
# 7200 = toutes les 2 h, 1800 = toutes les 30 min.
HEARTBEAT_INTERVAL = 7200
# Priorité ntfy du signe de vie et de la notif de lancement : 3 = normale, 4 = haute
# (bannière + son), 5 = urgente (passe même en mode Ne pas déranger).
# Les alertes « nouvel event / tournoi dispo » restent toujours en 5.
HEARTBEAT_PRIORITY = 4

# Textes des boutons tels qu'affichés sur le site (en français).
# Les apostrophes ' et ’ sont traitées comme équivalentes.
TEXT_EVENT_DETAILS = "Détails de l'événement"
TEXT_CONFIRM_SERIES = "Confirmer série de tournoi"
TEXT_APPLY = "Poser sa candidature"
TEXT_VERIFY_REGISTER = "Vérifier le contenu et s'inscrire"

# Si une dernière fenêtre de confirmation apparaît après "Vérifier le contenu et s'inscrire",
# le bot essaiera de cliquer sur l'un de ces boutons (texte exact).
FINAL_CONFIRM_TEXTS = ["S'inscrire", "Confirmer", "Confirmer l'inscription", "OK"]

# Libellés possibles du filtre de région
REGION_FILTER_LABELS = ["Région du tournoi", "Région", "Region", "Zone"]

# Textes possibles du bouton « page suivante » de la pagination
NEXT_PAGE_TEXTS = ["Suivant", "Page suivante", "Next", ">", "›", "»", "→"]

# Boutons éventuels pour appliquer le filtre
FILTER_APPLY_TEXTS = ["Rechercher", "Appliquer", "Valider", "Recherche"]

HOME_URL = "https://www.bandai-tcg-plus.com/home"
