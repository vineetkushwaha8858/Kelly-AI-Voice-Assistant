from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from livekit.api import AccessToken, VideoGrants
from dotenv import load_dotenv
import os
import uvicorn

# ---------------- ENV ----------------
load_dotenv()

LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

if not LIVEKIT_API_KEY or not LIVEKIT_API_SECRET:
    raise RuntimeError("❌ LIVEKIT_API_KEY or LIVEKIT_API_SECRET missing")

# ---------------- APP ----------------
app = FastAPI()

# 🔥 CORS (frontend ke liye REQUIRED)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # dev mode
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- TOKEN ROUTE ----------------
@app.get("/")
async def get_token():
    grants = VideoGrants(
        room_join=True,
        # room="kunal",.
        room="ai-chatbot",
        can_publish=True,
        can_publish_sources=["microphone"],
        can_subscribe=True,
        can_publish_data=True,
    )

    token = (
        AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
        .with_identity("vineet")
        .with_name("Web User")
        .with_grants(grants)
        .to_jwt()
    )

    return {"token": token}

# ---------------- MAIN ----------------
if __name__ == "__main__":
    print("🚀 Token Server running at http://127.0.0.1:8080")
    uvicorn.run(app, host="127.0.0.1", port=8080)

