from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    RunContext,
    WorkerOptions,
    cli,
    function_tool,
)
from livekit.plugins import deepgram, elevenlabs, google, silero, cartesia
import requests
import json
import os

from dotenv import load_dotenv
load_dotenv()

from config import SYSTEM_PROMPT

@function_tool
async def check_availability(
    context: RunContext,
    start_time: str,
    end_time: str,
):
    """Used to check availability of the doctor.
    Args:
        start_time: The start time of the appointment.
        end_time: The end time of the appointment.
    Returns:
        A JSON string containing the availability of the doctor.
    """
    try:
        url = os.getenv("N8N_WEBHOOK_URL")
        if not url:
            raise ValueError("N8N_WEBHOOK_URL is not set")
        data = {
            "action": "get_appointments",
            "start_time": start_time,
            "end_time": end_time,
        }
        response = requests.get(url, json=data)
        return json.dumps(response.json())
    except Exception as e:
        return json.dumps({"error": str(e)})

@function_tool
async def create_appointment(
    context: RunContext,
    start_time: str,
    end_time: str,
    attendees: str,
    description: str,
    summary: str,
):
    """Used to create an appointment.
    Args:
        start_time: The start time of the appointment.
        end_time: The end time of the appointment.
        attendees: The attendees of the appointment.
        description: The description of the appointment.
        summary: The Title of the appointment.
    Returns:
        A JSON string containing the created appointment.
    """
    try:
        url = os.getenv("N8N_WEBHOOK_URL")
        if not url:
            raise ValueError("N8N_WEBHOOK_URL is not set")
        data = {
            "action": "create_appointment",
            "start_time": start_time,
            "end_time": end_time,
            "attendees": attendees,
            "description": description,
            "summary": summary,
        }
        response = requests.get(url, json=data)
        return json.dumps(response.json())
    except Exception as e:
        return json.dumps({"error": str(e)})


async def entrypoint(ctx: JobContext):
    await ctx.connect()

    agent = Agent(
        instructions=SYSTEM_PROMPT,
        tools=[check_availability, create_appointment],
    )
    session = AgentSession(
        vad=silero.VAD.load(),
        # any combination of STT, LLM, TTS, or realtime API can be used
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(model="gemini-2.5-flash"),
        tts=cartesia.TTS(voice='228fca29-3a0a-435c-8728-5cb483251068'),
    )

    await session.start(agent=agent, room=ctx.room)
    await session.generate_reply(instructions="greet the user and ask about their day")


def download_files():
    """Download any required models or files."""
    print("Downloading required models...")
    
    # Download Silero VAD model
    silero.VAD.load()
    print("✓ Silero VAD model downloaded")
    
    # Download Deepgram model (if needed)
    # deepgram.STT(model="nova-3")  # This will download on first use
    print("✓ Deepgram model will be downloaded on first use")
    
    # Download ElevenLabs model (if needed)
    # elevenlabs.TTS()  # This will download on first use
    print("✓ ElevenLabs model will be downloaded on first use")
    
    print("All models downloaded successfully!")


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))