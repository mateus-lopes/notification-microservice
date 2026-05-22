from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import httpx
import uuid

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

app = FastAPI(title="Serviço de Notificações - PoC")

@app.post("/notify", response_model=NotificationResponseDTO)
def send_notification(request: NotificationRequestDTO):
  if "discord" in request.delivery.channels:
    discord_url = request.delivery.target.discord_url
    
    if not discord_url:
      raise HTTPException(status_code=400, detail="A URL do Discord é obrigatória para este canal.")
    
    discord_payload = {
      "content": f"**[{request.metadata.origin_app.upper()}] {request.payload.subject or 'Alerta'}**\n{request.payload.body}"
    }
    
    response = httpx.post(discord_url, json=discord_payload)
    
    if response.status_code not in (200, 204):
      raise HTTPException(status_code=500, detail=f"Falha ao enviar para o Discord: {response.text}")

  trace = request.metadata.trace_id or str(uuid.uuid4())
  
  return NotificationResponseDTO(
    status="success",
    message="Notificação processada com sucesso na PoC!",
    trace_id=trace
  )