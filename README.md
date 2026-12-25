<!-- PROJECT SHIELDS -->
[![NPM Version][npm-shield]][npm-url]
[![PyPI Version][pypi-shield]][pypi-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![Website][website-shield]][website-url]

<!-- PROJECT LOGO -->
<br />
<p align="center">
  <a href="https://videodb.io/">
    <img src="https://codaio.imgix.net/docs/_s5lUnUCIU/blobs/bl-RgjcFrrJjj/d3cbc44f8584ecd42f2a97d981a144dce6a66d83ddd5864f723b7808c7d1dfbc25034f2f25e1b2188e78f78f37bcb79d3c34ca937cbb08ca8b3da1526c29da9a897ab38eb39d084fd715028b7cc60eb595c68ecfa6fa0bb125ec2b09da65664a4f172c2f" alt="Logo" width="300" height="">
  </a>

  <h3 align="center">VideoDB Capture SDK</h3>

  <p align="center">
    Give your AI eyes and ears — capture and understand what's happening on any desktop in real-time.
    <br />
    <a href="https://docs.videodb.io"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="#-what-you-can-build">View Examples</a>
    ·
    <a href="#-quick-start">Quick Start</a>
    ·
    <a href="https://github.com/video-db/videodb-capture-quickstart/issues">Report Bug</a>
  </p>
</p>

---

## Use VideoDB in your agent

VideoDB lets an AI agent watch, search and clip video.

- **Claude**: [Add VideoDB from the plugin directory](https://videodb.io/claude?utm_source=github&utm_medium=readme&utm_campaign=videodb-capture-quickstart)
- **ChatGPT**: [Add VideoDB from the plugin directory](https://videodb.io/chatgpt?utm_source=github&utm_medium=readme&utm_campaign=videodb-capture-quickstart)
- **Claude Code**: `claude mcp add --transport http videodb https://mcp.videodb.io/mcp`
- **Cursor or any MCP client**: Add the remote MCP server and log in once: `https://mcp.videodb.io/mcp`

Free to start: $20 of credits, no credit card. [Steps for every client](https://docs.videodb.io/pages/mcp/connect?utm_source=github&utm_medium=readme&utm_campaign=videodb-capture-quickstart).

The Capture SDK below is for writing code against VideoDB yourself.

## Table of Contents

- [Use VideoDB in your agent](#use-videodb-in-your-agent)
- [What is VideoDB Capture?](#what-is-videodb-capture)
- [What You Can Build](#-what-you-can-build)
- [Architecture](#architecture)
- [Core Concepts](#core-concepts)
- [What You Get](#what-you-get)
- [Installation](#installation)
- [Prerequisites](#prerequisites)
- [Quick Start](#-quick-start)
- [Community & Support](#community--support)

---

## What is VideoDB Capture?

A real-time desktop capture SDK that lets your AI see and hear what's happening on a user's screen.

VideoDB Capture gives AI agents eyes and ears—stream screen, mic, and system audio for real-time processing, delivering structured insights (transcripts, visual descriptions, semantic indexes) in under 2 seconds.

**How it works:**
- Your backend creates sessions and mints short-lived tokens (API key stays secure on server)
- Desktop client streams media using the token (never sees your API key)
- VideoDB Cloud runs AI processing and delivers events via webhooks + WebSocket
- You control what AI pipelines to run (transcription, visual indexing, audio indexing)

## 🎬 What You Can Build

**The flow:** Backend creates session & token → Desktop streams media → Webhooks trigger AI → You get live events

### Featured Applications

Each app below is fully functional and can be run locally. They demonstrate different use cases:

| App | Use Case | What It Does |
|-----|----------|--------------|
| **[Pair Programmer](./examples/pair-programmer/README.md)** | 👁️ Agentic Skill for Coding Agents | Turn your coding agent into a screen aware, voice aware, context rich collaborator. Works with Claude Code, Cursor, Codex, and other skill compatible agents. |
| **[Focusd](./examples/focusd-productivity-tracker/README.md)** | 📊 Productivity Tracking | Records your screen all day, understands what you're working on, generates session summaries and daily recaps with actionable insights.|
| **[Call.md](./examples/call.md/README.md)** | 💼 Meeting Intelligence | Real-time AI meeting assistant with dual-channel transcription, live assists, MCP integration, and automated summaries.|
| **[Bloom](./examples/bloom)** | 🎥 Screen Recording | Local-first screen recorder with AI processing. Record, upload to VideoDB, and query with natural language.|
| **[Open Record & Replay](./examples/open-record-replay/README.md)** | 🤖 Agent Skill Creation | Record desktop workflows once and compile them into reusable AI-agent skills for reliable replay.|
| **[Chess Lens](./examples/chess-lens/README.md)** | ♟️ Real-Time Chess Coaching | Screen-aware chess coaching with instant engine tips, AI explanations, and session history.|

### Quickstart Examples

| App | Description |
|-----|-------------|
| [Node.js Quickstart](./quickstart/node-quickstart) | ⚡ Minimal example to get started fast |
| [Python Quickstart](./quickstart/python-quickstart) | 🐍 Python version of quickstart |

> 💡 **New to VideoDB?** Start with the [Node.js Quickstart](./quickstart/node-quickstart) or [Python Quickstart](./quickstart/python-quickstart) to understand the basics, then explore the featured apps.

## Architecture

![Capture Architecture](assets/capture-architecture.png)

**Key insight:** You control the AI. When you get the `capture_session.active` webhook, you decide which RTStreams to process and what prompts to use.

## Core Concepts

- **Backend**: Creating sessions & minting tokens (secure, server-side)
- **Desktop Client**: Capturing & streaming media (client-side, uses session token)
- **Control Plane**: Webhooks for durable session lifecycle events (`active`, `stopped`, `exported`)
- **Realtime Plane**: WebSockets for live transcripts, indexes, and UI updates
- **CaptureSession** (`cap-xxx`): Container for one capture run
- **RTStream** (`rts-xxx`): Real-time stream per channel where you start AI pipelines
- **Channel**: Recordable source like `mic:default`, `system_audio:default`, `display:1`

## What You Get

Your backend receives real-time structured events:

```json
{"channel": "transcript", "data": {"text": "Let's schedule the meeting for Thursday", "is_final": true}}
{"channel": "scene_index", "data": {"text": "User is viewing a Slack conversation..."}}
{"channel": "audio_index", "data": {"text": "Discussion about scheduling a team meeting"}}
```

All events include timestamps. Build timelines, search past moments, or trigger actions in real-time.

## Installation

```bash
# Node.js
npm install videodb

# Python
pip install "videodb[capture]"
```

Desktop capture runs on macOS 13+, Windows x64 and Linux x64. Linux is in preview and needs Ubuntu 22.04 or newer with PipeWire and a ScreenCast desktop portal.

## Prerequisites

1. **Get an API Key**: Sign up at [console.videodb.io](https://console.videodb.io)
2. **Set Environment Variable**: `export VIDEO_DB_API_KEY=your_api_key`

## 🚀 Quick Start

The SDK works in a 4-step flow:

### Step 1: Backend Creates Session

#### Node.js
```javascript
import { connect } from 'videodb';
const conn = connect();
const ws = await conn.connectWebsocket();
await ws.connect();

const session = await conn.createCaptureSession({
  endUserId: "user_abc",
  callbackUrl: "https://your-backend.com/webhooks/videodb",
  wsConnectionId: ws.connectionId,
  metadata: { app: "my-app" }
});

const token = await conn.generateClientToken(600);
console.log({ sessionId: session.id, token });
```

#### Python
```python
import videodb
conn = videodb.connect()

session = conn.create_capture_session(
    end_user_id="user_abc",
    collection_id="default",
    callback_url="https://your-backend.com/webhooks/videodb",
    metadata={"app": "my-app"}
)

token = conn.generate_client_token(expires_in=600)
print(f"Session: {session.id}, Token: {token}")
```

### Step 2: Desktop Starts Capture

The desktop client uses the token to stream media. It never sees your API key.

#### Node.js
```javascript
import { CaptureClient } from 'videodb/capture';

const client = new CaptureClient({
  sessionToken: token,
  clientName: 'capture-quickstart',
  // Your function. The recording needs a fresh client token after capture stops
  getRecorderToken: ({ sessionId }) => fetchFreshToken(sessionId)
});

await client.requestPermission('microphone');
await client.requestPermission('screen-capture');

const channels = await client.listChannels();
const micChannel = channels.mics.default;
const displayChannel = channels.displays.default;

await client.startSession({
  sessionId: session.id,
  channels: [
    {
      channelId: micChannel.id,
      type: 'audio',
      store: true
    },
    {
      channelId: displayChannel.id,
      type: 'video',
      store: true
    }
  ]
});
```

#### Python
```python
import asyncio
from videodb.capture import CaptureClient

async def get_recorder_token(request):
    # Your function. The recording needs a fresh client token after capture stops
    return await fetch_fresh_token(request["sessionId"])

async def main():
    client = CaptureClient(
        client_token=token,
        client_name="capture-quickstart",
        get_recorder_token=get_recorder_token,
    )

    await client.request_permission("microphone")
    await client.request_permission("screen_capture")

    channels = await client.list_channels()
    mic = channels.mics.default
    display = channels.displays.default

    mic.store = True
    display.store = True
    display.is_primary = True

    await client.start_session(
        capture_session_id=session.id,
        channels=[mic, display],
    )

asyncio.run(main())
```

Set `store` to true on every channel if you want the recording later. With `store` off, you get the live streams and nothing is kept.

### Step 3: Backend Triggers AI Pipelines

VideoDB sends webhooks when the session is active. Use this to start AI processing.

#### Node.js
```javascript
// Webhook handler: Start AI on active streams
if (payload.event === "capture_session.active") {
  const cap = await conn.getCaptureSession(payload.capture_session_id);

  // Start transcription on an audio stream
  const mic = cap.rtstreams.find((rts) => rts.mediaTypes?.includes("audio"));
  await mic.startTranscript();
  await mic.indexAudio({ prompt: "Extract action items" });

  // Start visual indexing on the screen
  const screen = cap.rtstreams.find((rts) => rts.mediaTypes?.includes("video"));
  await screen.indexVisuals({ prompt: "Describe screen activity" });
}
```

#### Python
```python
# Webhook handler: Start AI on active streams
if payload["event"] == "capture_session.active":
    cap = conn.get_capture_session(payload["capture_session_id"])

    # Start transcription on mic
    if mics := cap.get_rtstream("mic"):
        mics[0].start_transcript()
        mics[0].index_audio(prompt="Extract action items")

    # Start visual indexing on screen
    if displays := cap.get_rtstream("screen"):
        displays[0].index_visuals(prompt="Describe screen activity")
```

### Step 4: Backend Receives Live Events

Connect via WebSocket to consume real-time transcripts and insights.

#### Node.js
```javascript
const ws = await conn.connectWebsocket();
await ws.connect();

// Receive live events
for await (const ev of ws.receive()) {
  if (ev.channel === "transcript") {
    console.log(`Transcript: ${ev.data.text}`);
  }
}
```

#### Python
```python
ws_wrapper = conn.connect_websocket()
ws = await ws_wrapper.connect()

# Receive live events
async for ev in ws.receive():
    if ev["channel"] == "transcript":
        print(f"Transcript: {ev['data']['text']}")
```

## Community & Support

- **Docs**: [docs.videodb.io](https://docs.videodb.io)
- **Issues**: [GitHub Issues](https://github.com/video-db/videodb-capture-quickstart/issues)
- **Discord**: [Join community](https://discord.gg/py9P639jGz)
- **Console**: [Get API key](https://console.videodb.io)

---

<p align="center">Made with ❤️ by the <a href="https://videodb.io">VideoDB</a> team</p>

---

<!-- MARKDOWN LINKS & IMAGES -->
[npm-shield]: https://img.shields.io/npm/v/videodb?style=for-the-badge
[npm-url]: https://www.npmjs.com/package/videodb
[pypi-shield]: https://img.shields.io/pypi/v/videodb?style=for-the-badge
[pypi-url]: https://pypi.org/project/videodb/
[stars-shield]: https://img.shields.io/github/stars/video-db/videodb-capture-quickstart.svg?style=for-the-badge
[stars-url]: https://github.com/video-db/videodb-capture-quickstart/stargazers
[issues-shield]: https://img.shields.io/github/issues/video-db/videodb-capture-quickstart.svg?style=for-the-badge
[issues-url]: https://github.com/video-db/videodb-capture-quickstart/issues
[website-shield]: https://img.shields.io/website?url=https%3A%2F%2Fvideodb.io%2F&style=for-the-badge&label=videodb.io
[website-url]: https://videodb.io/
