import uuid
from sqlalchemy import Column, String, Boolean
from sqlalchemy.dialects.postgresql import UUID

from .database import Base


class DiseasePrediction(Base):
    __tablename__ = "disease_prediction"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    image_path = Column(String, nullable=False)
    prediction_detail = Column(String, nullable=False)
    healthy = Column(Boolean, nullable=False)
