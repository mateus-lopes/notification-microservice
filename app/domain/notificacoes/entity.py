from dataclasses import dataclass


@dataclass
class NotificationMetadata:
    origin_app: str
    priority: str = "normal"
    trace_id: str | None = None


@dataclass
class NotificationTarget:
    email_address: str | None = None
    discord_url: str | None = None


@dataclass
class NotificationDelivery:
    channels: list[str]
    target: NotificationTarget


@dataclass
class NotificationPayload:
    subject: str | None
    body: str


@dataclass
class Notification:
    metadata: NotificationMetadata
    delivery: NotificationDelivery
    payload: NotificationPayload
