from flask import Flask, jsonify
from flask_cors import CORS
from livekit import api
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/token")
def token():
    print("🟢 /token called from browser")

    token = (
        api.AccessToken(
            os.getenv("LIVEKIT_API_KEY"),
            os.getenv("LIVEKIT_API_SECRET"),
        )
        .with_identity("web-user")
        .with_grants(
            api.VideoGrants(
                room="kelly-room",
                room_join=True,
                can_publish=True,
                can_subscribe=True,
            )
        )
    )

    jwt = token.to_jwt()
    print("🟢 JWT GENERATED (length):", len(jwt))

    return jsonify({"token": jwt})

if __name__ == "__main__":
    app.run(port=8000, debug=True)