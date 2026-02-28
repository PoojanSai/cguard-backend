# app/services/ml_client.py
#
# ══════════════════════════════════════════════════════════════════════════════
# ML MODEL INTEGRATION POINT
# ══════════════════════════════════════════════════════════════════════════════
#
# This file is the ONLY place the ML model is called from.
# The ML team needs to replace the stub `get_prediction()` below with their
# actual model logic.
#
# CONTRACT — get_prediction() must always return a dict with exactly:
#
#   {
#       "prediction":    str,    # e.g. "Spam" or "Not Spam"
#       "confidence":    float,  # 0.0 – 1.0  (e.g. 0.93)
#       "model_version": str,    # e.g. "v1.0"
#   }
#
# If the model cannot produce a result, raise an Exception.
# The service layer (spam_service.py) will handle it and return HTTP 500.
#
# ══════════════════════════════════════════════════════════════════════════════


def get_prediction(text: str) -> dict:
    """
    STUB — Replace this function body with the real ML model call.

    Args:
        text (str): The raw input text or URL to classify.

    Returns:
        dict: { "prediction": str, "confidence": float, "model_version": str }
    """

    # ── TODO (ML Team): replace everything below this line ───────────────────
    #
    # Example of what real integration might look like:
    #
    #   from app.ml.model import spam_model          # your model module
    #   result = spam_model.predict(text)
    #   return {
    #       "prediction": result.label,              # "Spam" or "Not Spam"
    #       "confidence": round(result.confidence, 4),
    #       "model_version": spam_model.version,
    #   }
    #
    # ── PLACEHOLDER (returns dummy data until ML model is ready) ─────────────

    return {
        "prediction": "Not Spam",      # dummy
        "confidence": 0.50,            # dummy — 50% means "no real prediction"
        "model_version": "stub-0.0",   # clearly marks as stub
    }
