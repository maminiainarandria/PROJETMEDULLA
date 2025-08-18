import requests

# --- Configuration ---
GLPI_URL = "http://pnm.medulla-tech.io/glpi/apirest.php"
APP_TOKEN = "JDX9rbx24Au92g2GMwywBh5xiv93Z2M9Ob8JFxQX"
API_TOKEN = "gFzN8wCe1OFaNCIphPBQ2rp67FFfbwv8bkUy0Ycj"

# --- Connexion à la session ---
def init_session():
    headers = {
        "App-Token": APP_TOKEN,
        "Authorization": f"user_token {API_TOKEN}"
    }
    r = requests.get(f"{GLPI_URL}/initSession", headers=headers)
    r.raise_for_status()
    return r.json()["session_token"]

# --- Création ticket ---
def create_ticket(session_token, title, content):
    headers = {
        "App-Token": APP_TOKEN,
        "Session-Token": session_token,
        "Content-Type": "application/json"
    }
    payload = {
        "input": {
            "name": title,
            "content": content
        }
    }
    r = requests.post(f"{GLPI_URL}/Ticket", headers=headers, json=payload)
    r.raise_for_status()
    return r.json()["id"]

# --- Upload capture ---
def upload_document(session_token, ticket_id, file_path):
    headers = {
        "App-Token": APP_TOKEN,
        "Session-Token": session_token
    }
    files = {
        "uploadManifest": (None, '{"input": {"name": "screenshot.png","_filename":"screenshot.png","items_id": %d,"itemtype": "Ticket"}}' % ticket_id, 'application/json'),
        "file": open(file_path, "rb")
    }
    r = requests.post(f"{GLPI_URL}/Document", headers=headers, files=files)
    r.raise_for_status()
    return r.json()

# --- Déconnexion ---
def kill_session(session_token):
    headers = {
        "App-Token": APP_TOKEN,
        "Session-Token": session_token
    }
    requests.get(f"{GLPI_URL}/killSession", headers=headers)

# --- Exemple d’utilisation ---
if __name__ == "__main__":
    session = init_session()
    ticket_id = create_ticket(session, "Bug avec l’application", "Voici une capture d’écran du problème")
    print(f"✅ Ticket créé avec ID {ticket_id}")

    # Joindre capture d’écran
    resp = upload_document(session, ticket_id, "screenshot.png")
    print("📎 Capture ajoutée :", resp)

    kill_session(session)
