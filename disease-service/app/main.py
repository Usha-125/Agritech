import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from . import models
from .database import engine, get_db
from .kafka_producer import publish_prediction
from .utils import random_prediction

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

IMAGE_SAVE_PATH = os.getenv("IMAGE_SAVE_PATH", "/app/images")


@app.post("/predict")
async def predict(file: UploadFile = File(...), db: Session = Depends(get_db)):
    # save file
    if not os.path.exists(IMAGE_SAVE_PATH):
        os.makedirs(IMAGE_SAVE_PATH, exist_ok=True)
    file_extension = os.path.splitext(file.filename)[1]
    image_id = uuid.uuid4()
    image_name = f"{image_id}{file_extension}"
    image_path = os.path.join(IMAGE_SAVE_PATH, image_name)
    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    healthy, detail = random_prediction()
    pred = models.DiseasePrediction(
        id=image_id,
        image_path=image_path,
        prediction_detail=detail,
        healthy=healthy,
    )
    db.add(pred)
    db.commit()
    db.refresh(pred)

    # kafka event
    try:
        publish_prediction(pred.id, pred.healthy)
    except Exception as e:
        # log but don't block
        print(f"Failed to publish kafka event: {e}")

    return {"id": str(pred.id), "healthy": pred.healthy, "detail": pred.prediction_detail}
