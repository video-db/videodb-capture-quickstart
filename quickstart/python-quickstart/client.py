import asyncio
import requests
import sys
from videodb.capture import CaptureClient

BACKEND_URL = "http://localhost:5002"


def create_session():
    """Creates a capture session via the backend."""
    try:
        print(f"Connecting to backend at {BACKEND_URL}...")
        resp = requests.post(f"{BACKEND_URL}/init-session", json={}, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.ConnectionError:
        print(f"Cannot connect to backend at {BACKEND_URL}")
        print("  Make sure the backend is running: python backend.py")
        sys.exit(1)
    except Exception as e:
        print(f"Failed to create session: {e}")
        sys.exit(1)


def fetch_token():
    """Gets a new client token from the backend."""
    resp = requests.post(f"{BACKEND_URL}/token", timeout=10)
    resp.raise_for_status()
    return resp.json()["token"]


async def watch_events(client):
    """Prints recorder events. Each one is a dict with "event" and "payload"."""
    async for ev in client.events():
        name, payload = ev["event"], ev["payload"]
        if name == "recording-live":
            print("Live streams are ready.")
        elif name == "recording-notice":
            state = "active" if payload.get("active") else "cleared"
            print(f"Notice {payload.get('code')}: {state}")


async def run_capture(token, session_id):
    """Captures screen and audio, streaming to VideoDB."""
    print("\n--- Starting Capture Client ---")

    async def get_recorder_token(request):
        """The recording needs a fresh token after capture stops."""
        # Older unfinished recordings on this computer ask too. Answer only for this session.
        if request.get("sessionId") != session_id:
            return None
        return await asyncio.to_thread(fetch_token)

    # Keep client_name stable. After a restart, recordings are found by it.
    client = CaptureClient(
        client_token=token,
        client_name="capture-quickstart",
        get_recorder_token=get_recorder_token,
    )

    try:
        print("Requesting Permissions...")
        await client.request_permission("microphone")
        await client.request_permission("screen_capture")

        print("\nDiscovering Channels...")
        channels = await client.list_channels()
        for ch in channels.all():
            print(f"  - {ch.id} ({ch.type}): {ch.name}")

        mic = channels.mics.default
        display = channels.displays.default
        system_audio = channels.system_audio.default

        selected_channels = [c for c in [mic, display, system_audio] if c]
        if not selected_channels:
            print("No channels found.")
            return

        # store=True saves the recording to VideoDB after capture stops.
        # Without this, streams are processed in real-time but not persisted.
        for ch in selected_channels:
            ch.store = True
        if display:
            display.is_primary = True

        print(f"\nStarting Recording with {len(selected_channels)} channel(s):")
        for ch in selected_channels:
            print(f"  - {ch.type}: {ch.id}")

        # Listen before starting, so no event is missed.
        events_task = asyncio.create_task(watch_events(client))

        # start_session returns as soon as recording begins. The live streams
        # attach a moment later and the client emits "recording-live".
        await client.start_session(
            capture_session_id=session_id,
            channels=selected_channels,
        )

        print("\nRecording... Press Enter to stop (or Ctrl+C to force quit).")

        # Wait for Enter key in a background thread
        loop = asyncio.get_running_loop()
        await loop.run_in_executor(None, input)

        # Graceful stop
        print("\nStopping capture...")
        await client.stop_session()
        # Waits for the recording to finish processing before it returns.
        print("Finishing the recording. This can take a minute...")
        await client.shutdown()
        events_task.cancel()
        print("Capture stopped.")

    except Exception as e:
        print(f"Capture error: {e}")


async def main():
    print("=" * 60)
    print("VideoDB Capture Client - Python Quickstart")
    print("=" * 60)

    session_data = create_session()
    token = session_data["token"]
    session_id = session_data["session_id"]
    print("Session created successfully")
    print(f"  Token: {token[:10]}...")
    print(f"  Session ID: {session_id}\n")

    await run_capture(token, session_id)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nForce quit. The server will detect the disconnect and clean up.")
        sys.exit(1)
