import os
import tempfile
from services.speech_service import transcribe_audio
from flask import Blueprint, request, jsonify
from extensions import db
from models.transcription import Transcription

transcription_bp = Blueprint(
    "transcription", __name__, url_prefix="/api/transcriptions"
)

# CREATE
@transcription_bp.route("/", methods=["POST"])
def create_transcription():
    data = request.get_json()

    if not data or not data.get("transcription_text", "").strip():
        return jsonify({"error": "Transcription text is required"}), 400

    transcript = Transcription(
        title=data.get("title", "Untitled Recording"),
        transcription_text=data["transcription_text"],
        language=data.get("language"),
        duration=data.get("duration", 0)
    )

    db.session.add(transcript)
    db.session.commit()

    return jsonify({"message": "Saved successfully", "id": transcript.id}), 201


# READ
@transcription_bp.route("/", methods=["GET"])
def get_transcriptions():
    records = Transcription.query.order_by(
        Transcription.created_at.desc()
    ).all()

    return jsonify([
        {
            "id": r.id,
            "title": r.title,
            "transcription_text": r.transcription_text,
            "language": r.language,
            "duration": r.duration,
            "created_at": r.created_at.isoformat()
        } for r in records
    ])


# UPDATE
@transcription_bp.route("/<int:id>", methods=["PUT"])
def update_transcription(id):
    record = db.session.get(Transcription, id)

    if not record:
        return jsonify({"error": "Transcription not found"}), 404

    data = request.get_json()

    if "title" in data:
        record.title = data["title"]

    if "transcription_text" in data:
        if not data["transcription_text"].strip():
            return jsonify({"error": "Text cannot be empty"}), 400
        record.transcription_text = data["transcription_text"]

    db.session.commit()

    return jsonify({"message": "Updated successfully"})


# DELETE
@transcription_bp.route("/<int:id>", methods=["DELETE"])
def delete_transcription(id):
    record = db.session.get(Transcription, id)

    if not record:
        return jsonify({"error": "Transcription not found"}), 404

    db.session.delete(record)
    db.session.commit()

    return jsonify({"message": "Deleted successfully"})

@transcription_bp.route("/transcribe-audio", methods=["POST"])
def transcribe_audio_api():

    if "audio" not in request.files:
        return jsonify({"error": "No audio file received"}), 400

    audio_file = request.files["audio"]

    if not audio_file.filename:
        return jsonify({"error": "No audio file selected"}), 400

    allowed_extensions = {
        ".wav", ".mp3", ".m4a", ".webm", ".ogg", ".mpeg", ".mp4"
    }

    extension = os.path.splitext(audio_file.filename)[1].lower()

    if extension not in allowed_extensions:
        return jsonify({"error": "Unsupported audio format"}), 400

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension, delete=False
        ) as temp_file:
            audio_file.save(temp_file)
            temp_path = temp_file.name

        result = transcribe_audio(temp_path)

        return jsonify({
            "text": result["text"],
            "language": result["language"],
            "duration": result["duration"]
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
