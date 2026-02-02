# -*- coding: utf-8 -*-

import speech_recognition as sr
import pyttsx3
import webbrowser
import time
import urllib.parse
import sys

#configuration vocale
engine = pyttsx3.init()
engine.setProperty("rate", 150)

def parler(texte):
    print(f" Assistant : {texte}")
    engine.say(texte)
    engine.runAndWait()

#ecoute micro
def ecouter():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 J'écoute...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            texte = recognizer.recognize_google(audio, language="fr-FR")
            print(f"👤 Vous : {texte}")
            return texte.lower()
        except:
            return ""

#bases de sites
SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "instagram": "https://www.instagram.com",
    "tiktok": "https://www.tiktok.com",
    "snapchat": "https://www.snapchat.com",
    "whatsapp": "https://web.whatsapp.com",
    "twitter": "https://twitter.com",
    "x": "https://twitter.com",
    "linkedin": "https://www.linkedin.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
    "netflix": "https://www.netflix.com",
    "amazon": "https://www.amazon.com"
}

#actions
def ouvrir_site(nom):
    url = SITES.get(nom)
    if url:
        webbrowser.open(url)
        return f"{nom.capitalize()} est ouvert"
    return None

def recherche_google(texte):
    query = urllib.parse.quote(texte)
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    return f"Voici ce que j'ai trouvé pour {texte}"

#analyse des commandes
def analyser_commande(requete):

    if "bonjour" in requete:
        return "Bonjour !"

    if "heure" in requete:
        return f"Il est {time.strftime('%H:%M')}."

    if "au revoir" in requete or "stop" in requete:
        parler("Au revoir ! À bientôt.")
        sys.exit()

    #ouverture des sites
    if "ouvre" in requete or "ouvrir" in requete:
        for site in SITES:
            if site in requete:
                return ouvrir_site(site)

    #recherce automatique google
    mots_declencheurs = [
        "qui est",
        "cherche",
        "recherche",
        "informations sur",
        "c'est quoi",
        "explique",
        "definition de"
    ]

    for mot in mots_declencheurs:
        if requete.startswith(mot):
            sujet = requete.replace(mot, "").strip()
            return recherche_google(sujet)

    #par défaut envoie vers google
    return recherche_google(requete)

#boucle principale
def lancer_assistant():
    parler("Assistant intelligent activé. Je vous écoute.")

    while True:
        requete = ecouter()
        if requete:
            reponse = analyser_commande(requete)
            parler(reponse)

#lancement
if __name__ == "__main__":
    lancer_assistant()
