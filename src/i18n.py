"""
Language handling for the tiptoi® Manager Linux port.

German is the source language of this port (it mirrors the official manager's
wording). Translations are keyed by that German source string, so call sites
simply read `_("Ihr Stift")`.

French strings were taken from Ravensburger's own LocalizationFile.txt where
the wording exists there, otherwise translated to match its tone.

The language is read at startup, in this order:

1. ``TIPTOI_MANAGER_LANG`` environment variable (handy for testing), e.g.
   ``TIPTOI_MANAGER_LANG=fr ./run.sh``
2. ``~/.config/tiptoi-manager/config.json``: ``{"language": "fr"}``
3. German (the original German UI)

The chosen UI language also selects the product-catalog locale
(``de_DE`` / ``fr_FR``) and the header logo, so "manager in French" means
"French stories are offered and written to the pen".
"""

import json
import os
from typing import Dict

CONFIG_DIR = os.path.expanduser("~/.config/tiptoi-manager")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

#: Languages this port can display (native names, shown in the menu).
LANGUAGES: Dict[str, str] = {
    "de": "Deutsch",
    "fr": "Français",
}

#: Language -> Ravensburger cloud API locale.
LOCALES: Dict[str, str] = {
    "de": "de_DE",
    "fr": "fr_FR",
}

#: Language -> logo asset suffix (assets/logo_<x>.png).
LOGO_SUFFIX: Dict[str, str] = {
    "de": "de",
    "fr": "fr",
}

# Translation table: German source string -> French.
#
# Note: the sidebar navigation buttons are two-line labels, so their lines are
# translated separately ("Audiodateien" + "laden" -> "Charger des" +
# "fichiers audio") -- that is why the entries look like fragments.
_FR: Dict[str, str] = {
    # --- sidebar navigation (two lines each) ---
    "Audiodateien": "Charger des",
    "laden": "fichiers audio",
    "Produktkatalog": "Consulter",
    "ansehen": "le catalogue",
    "Stift und Inhalte": "Gérer le lecteur",
    "verwalten": "et les contenus",
    "Hilfe und": "Aide et",
    "Informationen": "informations",
    # --- header pen capsule ---
    "Ihr Stift": "Votre lecteur",
    "verbunden": "connecté",
    "nicht verbunden": "non connecté",
    "{value:.2f} GB frei": "{value:.2f} Go de libres",
    "0 GB frei": "0 Go de libres",
    "Stift sicher trennen": "Éjecter le lecteur en toute sécurité",
    # --- header menu ---
    "≡  Optionen": "≡  Options",
    "👤  Anmelden": "👤  Se connecter",
    "🧪 Test-Stift simulieren": "🧪 Simuler un lecteur de test",
    "📁 Stift-Ordner manuell wählen…": "📁 Choisir le dossier du lecteur…",
    "ℹ Über tiptoi® Manager Linux": "ℹ À propos du tiptoi® Manager Linux",
    "Über tiptoi® Manager Linux": "À propos du tiptoi® Manager Linux",
    "<h3>tiptoi® Manager für Linux</h3>": "<h3>tiptoi® Manager pour Linux</h3>",
    "<b>Version 5.0.2</b> (Nativer Linux-Port)": "<b>Version 5.0.2</b> (portage Linux natif)",
    "Dies ist eine <b>1:1 Kopie / Nachbildung</b> des offiziellen tiptoi® Managers für Linux-Systeme.<br><br>": (
        "Il s'agit d'une <b>copie / reproduction 1:1</b> du tiptoi® Manager officiel "
        "pour les systèmes Linux.<br><br>"
    ),
    "<b>Rechtlicher Hinweis / Urheberrecht:</b><br>": "<b>Avis juridique / droits d'auteur :</b><br>",
    "Sämtliche Bild-, Ton- und Grafik-Assets (Logos, Icons, Stiftmodelle, Produktkatalog) sowie die Marken <i>tiptoi®</i> und <i>Ravensburger</i> sind geistiges Eigentum und <b>Copyright der Ravensburger Verlag GmbH</b>.<br><br>": (
        "Tous les éléments visuels, sonores et graphiques (logos, icônes, modèles de lecteur, "
        "catalogue produits) ainsi que les marques <i>tiptoi®</i> et <i>Ravensburger</i> sont la "
        "propriété intellectuelle et restent sous <b>copyright de Ravensburger Verlag GmbH</b>.<br><br>"
    ),
    "Inoffizielles Community-Projekt für native Linux-Kompatibilität ohne Wine.": (
        "Projet communautaire non officiel pour une compatibilité Linux native sans Wine."
    ),
    "Ravensburger Konto": "Compte Ravensburger",
    "Ein Login ist für den tiptoi® Manager unter Linux nicht erforderlich.\nAlle Audiodateien und der Katalog werden direkt über die offiziellen CDN-Server geladen.": (
        "Aucune connexion n'est nécessaire pour le tiptoi® Manager sous Linux.\n"
        "Tous les fichiers audio et le catalogue sont chargés directement depuis les serveurs CDN officiels."
    ),
    "tiptoi® Stift-Verzeichnis wählen": "Choisir le dossier du lecteur tiptoi®",
    "Kein Stift erkannt": "Aucun lecteur détecté",
    "Im gewählten Verzeichnis wurde keine tiptoi® Kennung gefunden:\n{path}\n\nMöchten Sie dieses Verzeichnis als tiptoi® Stift initialisieren?": (
        "Aucun identifiant tiptoi® n'a été trouvé dans le dossier sélectionné :\n{path}\n\n"
        "Voulez-vous initialiser ce dossier comme lecteur tiptoi® ?"
    ),
    "Trennen fehlgeschlagen": "Éjection impossible",
    "Stift konnte nicht getrennt werden:\n{msg}": "Le lecteur n'a pas pu être éjecté :\n{msg}",
    "Test-Stift aktiviert": "Lecteur de test activé",
    "Ein simulierter tiptoi® Stift (REV4) wurde im Test-Ordner erstellt:\n{mock_dir}\n\nSie können jetzt Audiodateien direkt herunterladen und testen!": (
        "Un lecteur tiptoi® simulé (REV4) a été créé dans le dossier de test :\n{mock_dir}\n\n"
        "Vous pouvez maintenant télécharger et tester des fichiers audio directement !"
    ),
    # --- screens ---
    "Audiodateien laden": "Charger des fichiers audio",
    "Titel oder Suchbegriff…": "Titre ou mot-clé…",
    "Keine passenden tiptoi® Produkte gefunden.": "Aucun produit tiptoi® correspondant trouvé.",
    "Der Produktkatalog konnte nicht geladen werden:\n{message}": (
        "Le catalogue des produits n'a pas pu être chargé :\n{message}"
    ),
    "Produktkatalog ansehen": "Consulter le catalogue des produits",
    "Alle Kategorien": "Toutes les catégories",
    "Keine Produkte in dieser Kategorie gefunden.": "Aucun produit trouvé dans cette catégorie.",
    "Dateien auf Ihrem Stift": "Fichiers sur votre lecteur",
    "Kein tiptoi® Stift verbunden.\nBitte verbinden Sie Ihren Stift über das USB-Kabel.": (
        "Aucun lecteur tiptoi® connecté.\nVeuillez connecter votre lecteur avec le câble USB."
    ),
    "Keine Audiodateien auf dem Stift vorhanden.\nLaden Sie neue Dateien über den Reiter 'Audiodateien laden' herunter.": (
        "Aucun fichier audio sur le lecteur.\n"
        "Téléchargez de nouveaux fichiers via l'onglet « Charger des fichiers audio »."
    ),
    "Hilfe und Informationen": "Aide et informations",
    "So verbinden Sie Ihren tiptoi® Stift:": "Comment connecter votre lecteur tiptoi® :",
    "1. Schalten Sie Ihren tiptoi® Stift ein (Einschalttaste drücken, bis die Melodie ertönt).": (
        "1. Allumez votre lecteur tiptoi® (appuyez sur le bouton marche jusqu'à entendre la mélodie)."
    ),
    "2. Schließen Sie das mitgelieferte USB-Kabel an den Stift und an Ihren Computer an.": (
        "2. Branchez le câble USB fourni au lecteur et à votre ordinateur."
    ),
    "3. Der Stift wird unter Linux automatisch als Wechselspeicher eingebunden und oben rechts als 'verbunden' angezeigt.": (
        "3. Sous Linux, le lecteur est monté automatiquement comme stockage amovible et s'affiche "
        "en haut à droite comme « connecté »."
    ),
    "4. Wählen Sie im Reiter 'Audiodateien laden' das gewünschte Produkt aus und klicken Sie auf 'Laden'.": (
        "4. Dans l'onglet « Charger des fichiers audio », sélectionnez le produit souhaité et "
        "cliquez sur « Charger »."
    ),
    "Linux-Kompatibilitätshinweis": "Note de compatibilité Linux",
    "Diese Version des tiptoi® Managers läuft nativ unter Linux ohne Wine oder Virtualisierung. Das FAT16/FAT32 Dateisystem des Stifts wird direkt über Standard-Linux-Systemaufrufe verwaltet. Vor dem Abziehen des Kabels bitte immer die Auswerfen-Taste ⏏ drücken, damit alle Audiodaten sicher geschrieben werden.": (
        "Cette version du tiptoi® Manager fonctionne nativement sous Linux, sans Wine ni virtualisation. "
        "Le système de fichiers FAT16/FAT32 du lecteur est géré directement via les appels système Linux "
        "standard. Avant de débrancher le câble, appuyez toujours sur le bouton d'éjection ⏏ afin que "
        "toutes les données audio soient écrites en toute sécurité."
    ),
    "Rechtlicher Hinweis: 1:1 Kopie & Urheberrecht": "Avis juridique : copie 1:1 et droits d'auteur",
    "Diese Linux-Anwendung ist eine rein technische und optische 1:1 Kopie der offiziellen Benutzeroberfläche. Sämtliche Urheberrechte (Copyright) an allen verwendeten Grafik-, Bild- und Audio-Assets (einschließlich Logos, Icons, Produktkatalog-Cover und Stiftmodelle) liegen allein und uneingeschränkt bei der Ravensburger Verlag GmbH. tiptoi® und Ravensburger sind eingetragene Schutzmarken der Ravensburger Verlag GmbH.": (
        "Cette application Linux est une copie technique et visuelle 1:1 de l'interface officielle. "
        "Tous les droits d'auteur sur les éléments graphiques, visuels et audio utilisés (y compris les "
        "logos, icônes, couvertures du catalogue produits et modèles de lecteur) appartiennent "
        "exclusivement à Ravensburger Verlag GmbH. tiptoi® et Ravensburger sont des marques déposées "
        "de Ravensburger Verlag GmbH."
    ),
    # --- product detail dialog ---
    "Erfolgreich heruntergeladen!": "Téléchargement réussi !",
    "Download abgebrochen.": "Téléchargement interrompu.",
    "tiptoi® Produkt": "Produit tiptoi®",
    "Lade Bild…": "Chargement de l'image…",
    "Kein Bild": "Aucune image",
    "Alter: {age_from}-{age_to} Jahre": "Âge : {age_from}-{age_to} ans",
    "Art.-Nr. {pid}": "Réf. {pid}",
    "Auf den Stift laden": "Charger sur le lecteur",
    "Schließen": "Fermer",
    "Kein Stift angeschlossen": "Aucun lecteur connecté",
    "Bitte tiptoi® Stift per USB verbinden": "Veuillez connecter le lecteur tiptoi® en USB",
    "Keine Audiodatei verfügbar": "Aucun fichier audio disponible",
    "✓ Bereits auf dem Stift": "✓ Déjà sur le lecteur",
    "Lade Audiodatei herunter…": "Téléchargement du fichier audio…",
    "Übertrage auf Stift: {cur_mb:.1f} MB / {tot_mb:.1f} MB ({pct}%)": (
        "Transfert vers le lecteur : {cur_mb:.1f} Mo / {tot_mb:.1f} Mo ({pct} %)"
    ),
    "✓ Erfolgreich übertragen!": "✓ Transfert réussi !",
    "Fertig": "Terminé",
    "Die Audiodatei für '{name}' wurde erfolgreich auf den tiptoi® Stift übertragen!": (
        "Le fichier audio pour « {name} » a été transféré avec succès sur le lecteur tiptoi® !"
    ),
    "Fehler: {message}": "Erreur : {message}",
    "Download-Fehler": "Erreur de téléchargement",
    "Konnte Datei nicht laden: {message}": "Impossible de charger le fichier : {message}",
    # --- footer ---
    "Impressum & Datenschutz ↗": "Mentions légales & RGPD ↗",
    "Kein Stift verbunden": "Aucun lecteur connecté",
    "tiptoi® Stift {serial}": "Lecteur tiptoi® {serial}",
    "Firmware-Version {fw}": "Version du firmware {fw}",
    # --- pen generations (src/pen.py) ---
    "Generation 1 (ohne Player)": "Génération 1 (sans Player)",
    "Generation 2 (mit Player)": "Génération 2 (avec Player)",
    "Generation 4 (tiptoi® WLAN)": "Génération 4 (tiptoi® WLAN)",
    "Generation 3 / 4": "Génération 3 / 4",
}

TRANSLATIONS: Dict[str, Dict[str, str]] = {"fr": _FR}

_current = "de"


def load() -> str:
    """Reads the language from the environment or the config file."""
    global _current
    lang = os.environ.get("TIPTOI_MANAGER_LANG", "")
    if not lang:
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                lang = json.load(f).get("language", "")
        except Exception:
            lang = ""
    _current = lang.strip().lower() if lang.strip().lower() in LANGUAGES else "de"
    return _current


def language() -> str:
    """Current language code ('de' or 'fr')."""
    return _current


def locale() -> str:
    """Ravensburger API locale for the current language."""
    return LOCALES.get(_current, "de_DE")


def logo_name() -> str:
    """Logo asset file name for the current language."""
    return f"logo_{LOGO_SUFFIX.get(_current, 'de')}.png"



def _(text: str) -> str:
    """Translates a German source string into the current language."""
    if _current == "de":
        return text
    return TRANSLATIONS.get(_current, {}).get(text, text)


load()
