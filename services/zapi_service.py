import requests
import os


def enviar_mensagem(numero, mensagem):

    try:

        url = (
            f"https://api.z-api.io/instances/"
            f"{os.getenv('ZAPI_INSTANCE_ID')}"
            f"/token/{os.getenv('ZAPI_TOKEN')}"
            "/send-text"
        )

        headers = {
            "Content-Type": "application/json",
            "Client-Token": os.getenv("ZAPI_CLIENT_TOKEN")
        }

        payload = {
            "phone": numero,
            "message": mensagem
        }

        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        return response.status_code

    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")
        return None