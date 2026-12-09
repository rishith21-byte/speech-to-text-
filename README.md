# SpeechText – Multilingual Speech-to-Text Application

## Overview

SpeechText is a web-based multilingual speech-to-text application that converts audio recordings into written text. It uses Faster-Whisper for speech recognition and Flask for backend development.

The application automatically detects the spoken language and generates transcription in the detected language's script. Users can upload audio files, view the converted text, save transcriptions, and manage their transcription history.

## Features

- **Audio Upload:** Upload audio recordings for transcription.
- **Multilingual Support:** Supports multiple languages, including English, Hindi, Telugu, Kannada and more.
- **Automatic Language Detection:** Detects the language spoken in the uploaded audio.
- **Speech-to-Text Conversion:** Converts spoken words into written text.
- **Transcription Management:** Save, view, update and delete transcription records.
- **MySQL Database:** Stores transcription text, detected language, audio duration and timestamps.
- **Dashboard:** Provides an interface for uploading audio and viewing transcription history.
- **Audio Format Support:** WAV, MP3, M4A, WebM, OGG, MP4 and MPEG (subject to decoder compatibility).

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Faster-Whisper | Speech recognition |
| MySQL | Database management |
| SQLAlchemy | Database integration |
| HTML | Frontend structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |

## Project Structure

```text
speech-text/
│
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── .env
│
├── models/
│   ├── __init__.py
│   └── transcription.py
│
├── routes/
│   ├── __init__.py
│   └── transcription_routes.py
│
├── services/
│   └── speech_service.py
│
├── templates/
│   └── dashboard.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── app.js
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/speech-text.git
```

### 2. Navigate to the Project Folder

```bash
cd speech-text
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Create a database:

```sql
CREATE DATABASE speech_to_text;
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=speech_to_text
```

Replace the password with your own MySQL password.

### 7. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

The Faster-Whisper model may download automatically the first time it is initialized.

## How It Works

1. The user uploads an audio file through the dashboard.
2. Flask receives the uploaded audio.
3. Faster-Whisper processes the audio.
4. The spoken language is automatically detected.
5. Speech is converted into text.
6. The transcription and detected language are displayed.
7. The user can save the transcription to MySQL.
8. Saved records can be viewed and managed through the dashboard.

## Database Information

The application stores the following information:

- Transcription ID
- Audio file title
- Transcribed text
- Detected language
- Audio duration
- Creation timestamp
- Last updated timestamp

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/transcriptions/` | Save a transcription |
| GET | `/api/transcriptions/` | Retrieve transcription history |
| PUT | `/api/transcriptions/<id>` | Update a transcription |
| DELETE | `/api/transcriptions/<id>` | Delete a transcription |
| POST | `/api/transcriptions/transcribe-audio` | Upload and transcribe audio |

## Important Notes

- The application uses automatic language detection.
- Transcription accuracy depends on audio quality, background noise and language detection.
- The current implementation processes uploaded audio files rather than providing live streaming transcription.
- The application requires a working MySQL installation.
- The initial Faster-Whisper model download requires an internet connection.

## Future Enhancements

- Real-time speech transcription.
- Translation between supported languages.
- Export transcriptions as TXT or PDF.
- Improved transcription accuracy.
- Advanced search and filtering for transcription history.

## Author

Rishith P Shetty

Electronics and Communication Engineering

## License

This project is developed for educational and academic purposes.
