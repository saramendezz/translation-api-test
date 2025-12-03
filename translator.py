TRANSLATIONS = {
    ("apple", "es-ES"): "manzana",
    ("bread", "de-DE"): "brot",
    ("lemon", "it-IT"): "limone",
}

def translate(query:str, locale:str) -> str:
    print("probando git")
    return TRANSLATIONS.get((query, locale), "N/A")