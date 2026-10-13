from fastapi import FastAPI, Request, HTTPException

import logging

from logging.handlers import RotatingFileHandler

from transformers import get_transformer

from mis_service import send_to_mis


# 🔹 Logging setup
handler = RotatingFileHandler(
    "app.log",
    maxBytes=5 * 1024 * 1024,
    backupCount=3
)

logging.basicConfig(
    handlers=[handler],
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


app = FastAPI()


@app.post("/api/leads")
async def receive_lead(request: Request):

    # 🔹 Safe JSON parsing
    try:

        incoming = await request.json()

    except Exception:

        logging.error("INVALID JSON RECEIVED")

        raise HTTPException(
            400,
            "Invalid JSON"
        )

    source = incoming.get("source")

    if not source:

        logging.error("MISSING SOURCE")

        raise HTTPException(
            400,
            "Source required"
        )

    data = incoming.get("data", {})

    transformer = get_transformer(source)

    if not transformer:

        logging.error(
            f"UNKNOWN SOURCE | SOURCE={source}"
        )

        raise HTTPException(
            400,
            f"Unknown source: {source}"
        )

    payload = transformer(data)

    logging.info(
        f"RECEIVED | SOURCE={source} | DATA={payload}"
    )

    try:

        # ✅ IMPORTANT CHANGE
        mis_response = await send_to_mis(payload)

    except Exception as e:

        logging.error(
            f"MIS FAILURE | "
            f"ERROR={str(e)} | "
            f"DATA={payload}"
        )

        raise HTTPException(
            500,
            "MIS API failed"
        )

    return {
        "status": "success",
        "mis_response": mis_response
    }