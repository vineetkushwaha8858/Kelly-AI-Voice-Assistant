# 🎙️ Kelly AI – Real-Time Voice Assistant

A modern real-time AI Voice Assistant built using **LiveKit Agents**, **Python**, **Flask**, and **WebRTC**. The assistant enables natural voice conversations through a browser interface with live audio streaming, voice activity detection, turn detection, and an interactive animated UI.

---

## 🚀 Features

✅ Real-Time Voice Communication
✅ LiveKit Cloud Integration
✅ AI-Powered Voice Responses
✅ Voice Activity Detection (VAD)
✅ Turn Detection for Natural Conversations
✅ Browser-Based Interactive UI
✅ Microphone Mute / Unmute Controls
✅ Animated Listening & Speaking States
✅ Secure JWT Token Authentication
✅ Low-Latency Audio Streaming via WebRTC

---

## 🏗️ System Architecture

```text
User Microphone
       │
       ▼
Frontend (HTML/CSS/JS)
       │
       ▼
LiveKit Cloud
       │
       ▼
LiveKit Agent
(my_agent_script.py)
       │
       ▼
AI Processing Engine
       │
       ▼
Voice Response
       │
       ▼
Frontend Audio Playback
```

---

## 📂 Project Structure

```text
Real-time-voice-agent/
│
├── agents/
│
├── Backend/
│   └── test.py                 # Flask Token Server
│
├── Frontend/
│   ├── index.html              # Voice Assistant UI
│   └── lib/
│       └── livekit-client.js
│
├── get_token.py                # Token Generation Service
├── my_agent_script.py          # Main LiveKit Agent
├── requirements.txt
├── .env
├── .env.example
└── README.md
```

---

## ⚙️ Technologies Used

| Technology     | Purpose                  |
| -------------- | ------------------------ |
| Python         | Backend Development      |
| Flask          | Token API Server         |
| LiveKit        | Real-Time Communication  |
| WebRTC         | Audio Streaming          |
| HTML/CSS       | Frontend Interface       |
| JavaScript     | Client Logic             |
| LiveKit Agents | AI Voice Agent Framework |

---

## 📋 Prerequisites

Before running the project, ensure you have:

* Python 3.10+
* Git
* LiveKit Cloud Account
* API Credentials
* Modern Browser (Chrome Recommended)

---

## 🔧 Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Real-time-voice-agent.git
cd Real-time-voice-agent
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Configuration

Create a `.env` file in the project root:

```env
LIVEKIT_URL=wss://your-livekit-instance.livekit.cloud
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Running the Application

### Step 1 – Start Backend Server

```bash
cd Backend
python test.py
```

Server:

```text
http://127.0.0.1:8000
```

---

### Step 2 – Start LiveKit Agent

```bash
python my_agent_script.py dev
```

Expected Output:

```text
starting worker
registered worker
received job request
```

---

### Step 3 – Launch Frontend

```bash
cd Frontend
python -m http.server 8085
```

Open Browser:

```text
http://127.0.0.1:8085
```

---

## 🎯 Usage

1. Open the application in your browser.
2. Click **Start**.
3. Allow microphone permissions.
4. Speak naturally.
5. Kelly AI processes your input.
6. Receive real-time voice responses.

---

## 🔮 Future Enhancements

* Multi-Language Support
* OpenAI Realtime Integration
* Conversation History
* User Authentication
* Voice Customization
* Deployment with Docker
* Mobile Responsive Interface

---

```text
Frontend UI
Voice Interaction Screen
LiveKit Agent Logs
```

---

## 👨‍💻 Author

**Vineet Kushwaha**

MCA Graduate
AI/ML Developer | Python Developer | Voice AI Developer

---

##
