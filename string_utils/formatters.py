def title_case(text):
    """Converteer naar Title Case (Elk Woord Begint Met Hoofdletter)."""
    return text.title()

def snake_case(text):
    """Converteer naar snake_case (woorden_verbonden_met_laag_streepje)."""
    return text.lower().replace(" ", "_")

def camel_case(text):
    """Converteer naar camelCase (eersteWoordKleinDaarnaHoofdletters)."""
    words = text.split()
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])