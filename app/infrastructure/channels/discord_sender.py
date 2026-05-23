import httpx

from app.domain.notificacoes.entity import Notification


class DeliveryError(Exception):
    pass


class DiscordSender:
    def send(self, notification: Notification) -> None:
        discord_url = notification.delivery.target.discord_url
        if not discord_url:
            return

        discord_payload = {
            "content": (
                f"**[{notification.metadata.origin_app.upper()}] "
                f"{notification.payload.subject or 'Alerta'}**\n"
                f"{notification.payload.body}"
            )
        }

        response = httpx.post(discord_url, json=discord_payload)

        if response.status_code not in (200, 204):
            raise DeliveryError(
                f"Falha ao enviar para o Discord: {response.text}"
            )
