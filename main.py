from dotenv import load_dotenv

load_dotenv()

from services.supabase_service import buscar_contatos
from services.zapi_service import enviar_mensagem


def main():
    contatos = buscar_contatos()

    for contato in contatos:
        nome = contato["nome"]
        telefone = contato["telefone"]

        mensagem = f"Olá {nome}, tudo bem com você?"

        status = enviar_mensagem(
            telefone,
            mensagem
        )

        print(
            f"Mensagem enviada para {nome} - Status {status}"
        )


if __name__ == "__main__":
    main()