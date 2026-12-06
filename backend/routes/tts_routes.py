"""Text-to-Speech fallback endpoint for browsers lacking native te-IN or hi-IN voices."""

import io
import logging
from flask import Blueprint, jsonify, request, send_file

logger = logging.getLogger(__name__)
tts_bp = Blueprint("tts", __name__)

SUPPORTED_TTS_LANGS = {"en": "en", "te": "te", "hi": "hi"}


@tts_bp.post("/tts")
def synthesize_speech():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    language = (data.get("language") or "en").lower()

    if not text:
        return jsonify({"error": "Text is required for speech synthesis."}), 400

    tts_lang = SUPPORTED_TTS_LANGS.get(language, "en")
    # Keep synthesis responsive on mobile connections
    clipped_text = text[:1200]

    try:
        from gtts import gTTS

        audio_buffer = io.BytesIO()
        tts = gTTS(text=clipped_text, lang=tts_lang, tld="co.in" if tts_lang == "en" else "com", slow=False)
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return send_file(
            audio_buffer,
            mimetype="audio/mpeg",
            as_attachment=False,
            download_name=f"speech-{tts_lang}.mp3",
        )
    except Exception as exc:  # noqa: BLE001
        logger.warning("Backend TTS synthesis unavailable: %s", exc)
        return (
            jsonify(
                {
                    "error": "Voice audio service is currently unavailable. Please read the on-screen text.",
                    "detail": str(exc),
                }
            ),
            503,
        )
