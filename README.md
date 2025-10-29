# 🏥 Doctor Assistant - AI-Powered Voice Appointment Scheduler

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![LiveKit](https://img.shields.io/badge/LiveKit-Agents-green.svg)](https://livekit.io)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Try%20Now-brightgreen.svg)](https://mick-voice-assistant-mzuz5d.sandbox.livekit.io)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An intelligent voice assistant for "Better Call Paul" clinic that helps patients schedule appointments with Dr. Paul through natural conversation. Built with LiveKit Agents, this application provides seamless voice interaction for appointment booking.

## 🎯 Try It Now!

**👉 [Try the Voice Assistant](https://mick-voice-assistant-mzuz5d.sandbox.livekit.io)**

Click the link above to talk with our AI assistant and schedule an appointment with Dr. Paul at "Better Call Paul" clinic. Simply click "Start call" and speak naturally - the assistant will guide you through booking your appointment!

## ✨ Features

- 🎤 **Voice-First Interface**: Natural speech-to-text and text-to-speech interaction
- 📅 **Smart Appointment Scheduling**: Automated availability checking and booking
- 🤖 **AI-Powered Conversation**: Context-aware dialogue management
- 🔗 **N8N Integration**: Seamless workflow automation with N8N webhooks
- 🐳 **Docker Ready**: Easy deployment with Docker and Docker Compose
- 🔒 **Secure**: Environment-based configuration and non-root container execution

## 🏗️ Architecture

The application is built using:
- **LiveKit Agents**: Real-time voice AI framework
- **Deepgram**: Speech-to-text processing
- **ElevenLabs**: Text-to-speech synthesis
- **Google Gemini**: Large language model for conversation
- **N8N**: Workflow automation for appointment management

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- LiveKit server instance
- N8N instance with webhook endpoints
- API keys for Deepgram, ElevenLabs, and Google

### 1. Clone the Repository

```bash
git clone <repository-url>
cd doctor_assistant
```

### 2. Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
# LiveKit Configuration
LIVEKIT_URL=wss://your-livekit-server.com
LIVEKIT_API_KEY=your-livekit-api-key
LIVEKIT_API_SECRET=your-livekit-api-secret

# N8N Webhook Configuration
N8N_WEBHOOK_URL=https://your-n8n-instance.com/webhook/doctor-assistant

# Deepgram Configuration (for Speech-to-Text)
DEEPGRAM_API_KEY=your-deepgram-api-key

# ElevenLabs Configuration (for Text-to-Speech)
ELEVENLABS_API_KEY=your-elevenlabs-api-key

# Google Configuration (for LLM)
GOOGLE_API_KEY=your-google-api-key

# Application Configuration
APP_NAME=Doctor Assistant
APP_VERSION=0.1.0
DEBUG=false
LOG_LEVEL=INFO

# Security
SECRET_KEY=your-secret-key-here

# Database (if needed for future enhancements)
DATABASE_URL=sqlite:///app/data/doctor_assistant.db
```

### 3. Run with Docker Compose

```bash
# Build and start the application
docker-compose up --build

# Run in detached mode
docker-compose up -d --build
```

### 4. Run with Docker

```bash
# Build the image
docker build -t doctor-assistant .

# Run the container
docker run -d \
  --name doctor-assistant \
  --env-file .env \
  -p 8080:8080 \
  -v $(pwd)/data:/app/data \
  doctor-assistant
```

## 📋 Appointment Booking Process

The assistant follows a structured 9-step process:

1. **Greeting**: Warm welcome and introduction
2. **Name Collection**: Patient name gathering
3. **Email Verification**: Email collection with spelling confirmation
4. **Reason for Visit**: Symptoms and medical concerns
5. **Date Selection**: Preferred appointment date
6. **Time Selection**: Preferred appointment time
7. **Availability Check**: Real-time calendar verification
8. **Confirmation**: Appointment details review
9. **Booking**: Final appointment creation and confirmation

## 🛠️ Development

### Local Development Setup

1. **Install Dependencies**:
   ```bash
   # Using uv (recommended)
   uv sync
   
   # Or using pip
   pip install -e .
   ```

2. **Run Locally**:
   ```bash
   # Using uv
   uv run python agent_n8n.py
   
   # Or using python directly
   python agent_n8n.py
   ```

### Project Structure

```
doctor_assistant/
├── agent_n8n.py          # Main application entry point
├── config.py             # System prompts and configuration
├── hello.py              # Simple test script
├── pyproject.toml        # Python project configuration
├── Dockerfile            # Docker container definition
├── docker-compose.yml    # Docker Compose configuration
├── .dockerignore         # Docker ignore patterns
└── README.md             # Project documentation
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `LIVEKIT_URL` | LiveKit server WebSocket URL | ✅ |
| `LIVEKIT_API_KEY` | LiveKit API key | ✅ |
| `LIVEKIT_API_SECRET` | LiveKit API secret | ✅ |
| `N8N_WEBHOOK_URL` | N8N webhook endpoint URL | ✅ |
| `DEEPGRAM_API_KEY` | Deepgram API key for STT | ✅ |
| `ELEVENLABS_API_KEY` | ElevenLabs API key for TTS | ✅ |
| `GOOGLE_API_KEY` | Google API key for LLM | ✅ |
| `DEBUG` | Enable debug mode | ❌ |
| `LOG_LEVEL` | Logging level | ❌ |

### N8N Webhook Integration

The application expects N8N webhooks to handle:

- **GET** `/webhook/doctor-assistant` with `action: "get_appointments"`
- **POST** `/webhook/doctor-assistant` with `action: "create_appointment"`

Example webhook payload for appointment creation:
```json
{
  "action": "create_appointment",
  "start_time": "2024-01-15T10:00:00Z",
  "end_time": "2024-01-15T11:00:00Z",
  "attendees": "patient@example.com",
  "description": "Routine checkup",
  "summary": "Appointment with John Doe"
}
```

## 🐳 Docker Configuration

### Dockerfile Features

- **Multi-stage build** for optimized image size
- **Non-root user** for security
- **Health checks** for container monitoring
- **Volume mounting** for persistent data
- **Environment variable** support

### Docker Compose Services

- **doctor-assistant**: Main application service
- **Networking**: Isolated network for service communication
- **Volumes**: Persistent data storage
- **Health checks**: Automatic container health monitoring

## 📊 Monitoring and Logs

### Health Checks

The application includes health check endpoints:
- **HTTP**: `GET /health` - Basic health status
- **Docker**: Built-in health check with curl

### Logging

Logs are available through:
```bash
# Docker Compose
docker-compose logs -f doctor-assistant

# Docker
docker logs -f doctor-assistant
```

## 🔒 Security Considerations

- **Non-root execution**: Container runs as non-root user
- **Environment variables**: Sensitive data via environment
- **Network isolation**: Docker network for service communication
- **Health monitoring**: Regular health checks
- **Secret management**: Use Docker secrets or external secret management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the [LiveKit Agents documentation](https://docs.livekit.io/agents/)
- Review the [N8N webhook documentation](https://docs.n8n.io/integrations/builtin/cli-nodes/n8n-nodes-base.webhook/)

## 🗺️ Roadmap

- [ ] Multi-language support
- [ ] Appointment rescheduling capabilities
- [ ] Integration with popular calendar systems
- [ ] Advanced analytics and reporting
- [ ] Mobile app integration
- [ ] HIPAA compliance features

---

**Made with ❤️ for Better Call Paul Clinic**
