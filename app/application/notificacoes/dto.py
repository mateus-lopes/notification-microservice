from typing import List, Optional

from pydantic import BaseModel


class MetadataDTO(BaseModel):
    origin_app: str
    priority: Optional[str] = "normal"
    trace_id: Optional[str] = None


class TargetDTO(BaseModel):
    email_address: Optional[str] = None
    discord_url: Optional[str] = None


class DeliveryDTO(BaseModel):
    channels: List[str]
    target: TargetDTO


class PayloadDTO(BaseModel):
    subject: Optional[str] = None
    body: str


class NotificationRequestDTO(BaseModel):
    metadata: MetadataDTO
    delivery: DeliveryDTO
    payload: PayloadDTO


class NotificationResponseDTO(BaseModel):
    status: str
    message: str
    trace_id: str
