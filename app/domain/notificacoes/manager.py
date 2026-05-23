from app.domain.notificacoes.entity import Notification, NotificationDelivery, NotificationPayload


class DomainError(Exception):
    pass


class NotificationManager:
    def validar(self, delivery: NotificationDelivery, payload: NotificationPayload) -> None:
        if not payload.body or not payload.body.strip():
            raise DomainError("O corpo da notificação é obrigatório.")

        for channel in delivery.channels:
            if channel == "discord" and not delivery.target.discord_url:
                raise DomainError(
                    "A URL do Discord é obrigatória para este canal."
                )

    def validar_notification(self, notification: Notification) -> None:
        self.validar(notification.delivery, notification.payload)
