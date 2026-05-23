from fastapi import APIRouter, Depends, HTTPException

from app.application.notificacoes.dto import (
    NotificationRequestDTO,
    NotificationResponseDTO,
)
from app.application.notificacoes.service import NotificationService
from app.domain.notificacoes.manager import DomainError
from app.infrastructure.channels.discord_sender import DeliveryError

router = APIRouter(tags=["notificacoes"])


def _get_service() -> NotificationService:
    return NotificationService()


@router.post("/notify", response_model=NotificationResponseDTO)
def send_notification(
    request: NotificationRequestDTO,
    service: NotificationService = Depends(_get_service),
):
    try:
        return service.enviar(request)
    except DomainError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except DeliveryError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
