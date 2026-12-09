
from datetime import datetime
from extensions import db

class Transcription(db.Model):
    __tablename__ = "transcriptions"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    transcription_text = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(100))
    duration = db.Column(db.Float, default=0)

    created_at = db.Column(
        db.DateTime, default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
