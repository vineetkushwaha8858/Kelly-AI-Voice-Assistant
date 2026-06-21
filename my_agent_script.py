
# import os
# from dotenv import load_dotenv
# import logging
# import aiohttp

# load_dotenv()
# os.environ["NVIDIA_API_KEY"] = os.getenv("NVIDIA_API_KEY")
# os.environ["HTTP_PROXY"] = ""
# os.environ["HTTPS_PROXY"] = ""

# def fix_aiohttp_proxy():
#     original_init = aiohttp.ClientSession.__init__
#     def patched_init(self, *args, **kwargs):
#         kwargs.pop('proxy', None)
#         kwargs.pop('proxy_auth', None)
#         return original_init(self, *args, **kwargs)
#     aiohttp.ClientSession.__init__ = patched_init
#     print("✅ Proxy bug fixed!")

# fix_aiohttp_proxy()

# from livekit.agents import Agent, AgentServer, AgentSession, JobContext, JobProcess, cli
# from livekit.agents.llm import function_tool
# from livekit.plugins import silero
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# # 🔥 FIXED: DEBUG LOGGING
# logging.basicConfig(level=logging.DEBUG)  # INFO → DEBUG
# logger = logging.getLogger("kelly-agent")

# class KellyAgent(Agent):
#     def __init__(self):
#         super().__init__(
#             instructions="Your name is Kelly. Speak concisely in English. Friendly and curious.",
#         )
    
#     # 🔥 FIXED: on_enter greeting + log
#     async def on_enter(self):
#         logger.info("🔥 Kelly on_enter called!")  # Proper log
#         await self.session.say("Hi! my name is kelly  hoon. Kya help kar sakti hoon?", allow_interruptions=True)
#         logger.info("Kelly greeted user!")

# server = AgentServer()
# server.agent_name = "kelly-agent"
# server.dispatch_rules = [{"pattern": "*"}]

# def prewarm(proc: JobProcess):
#     proc.userdata["vad"] = silero.VAD.load()
# server.setup_fnc = prewarm

# @server.rtc_session()
# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}
    
#     logger.info(f"🔥 Job started for room: {ctx.room.name}")  # Debug log
    
#     session = AgentSession(
#     stt="assemblyai/universal-streaming:en",
#     llm="openai/gpt-4o-mini",
#     tts="cartesia/sonic-3:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
#     turn_detection=MultilingualModel(),
#     vad=ctx.proc.userdata["vad"],
#     # ← YE LINES ADD:
#     speech_timeout=8.0,        # Speech wait
#     silence_timeout=3.0,       # Silence detect
#     first_speech_timeout=15.0, # Initial wait
#     preemptive_generation=True
# )

    
#     await session.start(agent=KellyAgent(), room=ctx.room)

# if __name__ == "__main__":
#     cli.run_app(server)



import os
import logging
import aiohttp
from dotenv import load_dotenv

# ---------------- ENV SETUP ----------------
load_dotenv()

# ---------------- PROXY FIX ----------------
def fix_aiohttp_proxy():
    original_init = aiohttp.ClientSession.__init__

    def patched_init(self, *args, **kwargs):
        kwargs.pop("proxy", None)
        kwargs.pop("proxy_auth", None)
        return original_init(self, *args, **kwargs)

    aiohttp.ClientSession.__init__ = patched_init
    print("✅ Proxy bug fixed!")

fix_aiohttp_proxy()

# ---------------- LIVEKIT IMPORTS ----------------
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    JobProcess,
    cli,
)
from livekit.plugins import silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

# ---------------- LOGGING ----------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kelly-agent")

# ---------------- AGENT ----------------
class KellyAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions=(
                "Your name is Kelly. "
                "Speak concisely in English. "
                "Be friendly and helpful."
            ),
        )

# ---------------- SERVER ----------------
server = AgentServer()
server.agent_name = "kelly-agent"
server.dispatch_rules = [{"pattern": "*"}]

# ---------------- PREWARM ----------------
def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

server.setup_fnc = prewarm

# ---------------- ENTRYPOINT ----------------
@server.rtc_session()
async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}

    session = AgentSession(
        stt="assemblyai/universal-streaming:en",
        llm="openai/gpt-4o-mini",
        tts="cartesia/sonic-3:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
        resume_false_interruption=True,
        false_interruption_timeout=1.0,
    )

    agent = KellyAgent()
    print("called!!!")
    # STEP 1: Start session (MANDATORY)
    await session.start(agent=agent, room=ctx.room)

    #  STEP 2: AUTO GREETING FROM KELLY (THIS IS WHAT YOU WANTED)
    await session.say(
        "Hi Vineet , I am Kelly. Please speak.",
        allow_interruptions=True,
    )

# ---------------- MAIN ----------------
if __name__ == "__main__":
    cli.run_app(server)

