import uuid

from app.application.notificacoes.dto import (
    NotificationRequestDTO,
    NotificationResponseDTO,
)
from app.domain.notificacoes.entity import (
    Notification,
    NotificationDelivery,
    NotificationMetadata,
    NotificationPayload,
    NotificationTarget,
)
from app.domain.notificacoes.manager import NotificationManager
from app.infrastructure.channels.discord_sender import DiscordSender


class NotificationService:
    def __init__(self) -> None:
        self._manager = NotificationManager()
        self._discord = DiscordSender()

    def enviar(self, dados: NotificationRequestDTO) -> NotificationResponseDTO:
        notification = self._to_entity(dados)
        self._manager.validar_notification(notification)

        for channel in notification.delivery.channels:
            if channel == "discord":
                self._discord.send(notification)

        trace = notification.metadata.trace_id or str(uuid.uuid4())

        return NotificationResponseDTO(
            status="success",
            message="Notificação processada com sucesso na PoC!",
            trace_id=trace,
        )

    def _to_entity(self, dados: NotificationRequestDTO) -> Notification:
        return Notification(
            metadata=NotificationMetadata(
                origin_app=dados.metadata.origin_app,
                priority=dados.metadata.priority or "normal",
                trace_id=dados.metadata.trace_id,
            ),
            delivery=NotificationDelivery(
                channels=dados.delivery.channels,
                target=NotificationTarget(
                    email_address=dados.delivery.target.email_address,
                    discord_url=dados.delivery.target.discord_url,
                ),
            ),
            payload=NotificationPayload(
                subject=dados.payload.subject,
                body=dados.payload.body,
            ),
        )
