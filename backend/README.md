# Kelly Backend API

Backend API server for Kelly - The AI Skeptic Poet chatbot application.

## Features

- RESTful API endpoints for chat functionality
- Poetry response system with 9 different AI topics
- CORS enabled for frontend integration
- Request logging and error handling
- Health check endpoint for monitoring

## Installation

1. Navigate to the backend directory:
```powershell
cd backend
```

2. Install dependencies:
```powershell
npm install
```

## Running the Server

### Development Mode
```powershell
npm run dev
```

### Production Mode
```powershell
npm start
```

The server will start on port 3001 (configurable via .env file).

## API Endpoints

### Health Check
```
GET /api/health
```
Returns server status and timestamp.

### Get Greeting
```
GET /api/greeting
```
Returns Kelly's initial greeting poem.

### Chat Endpoint
```
POST /api/chat
Content-Type: application/json

{
  "message": "Your question about AI"
}
```
Sends a message to Kelly and receives a poetic response.

**Response:**
```json
{
  "role": "assistant",
  "content": "Kelly's poem response...",
  "timestamp": "2025-11-05T...",
  "messageReceived": "Your question about AI"
}
```

### Get Topics
```
GET /api/topics
```
Returns list of all available poetry topics.

### Get Specific Poem
```
GET /api/poem/:topic
```
Returns a specific poem by topic (greeting, agi, jobs, bias, understanding, creativity, safety, learning, default).

## Environment Variables

Create a `.env` file in the backend directory:

```env
PORT=3001
NODE_ENV=development
```

## Testing the API

### Using PowerShell:

**Health Check:**
```powershell
Invoke-RestMethod -Uri http://localhost:3001/api/health
```

**Send Chat Message:**
```powershell
$body = @{ message = "Will AI take my job?" } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:3001/api/chat -Method Post -Body $body -ContentType "application/json"
```

**Get All Topics:**
```powershell
Invoke-RestMethod -Uri http://localhost:3001/api/topics
```

## Response Topics

Kelly responds to messages about:
- **greeting** - Hello/Hi messages
- **agi** - AGI, sentience, consciousness
- **jobs** - Employment and automation
- **bias** - AI bias and fairness
- **understanding** - Does AI truly understand?
- **creativity** - AI art and creativity
- **safety** - AI dangers and safety
- **learning** - How to study AI
- **default** - Unclear questions

## Error Handling

All endpoints return appropriate HTTP status codes:
- 200 - Success
- 400 - Bad request (invalid input)
- 404 - Not found
- 500 - Server error

## CORS

CORS is enabled for all origins in development. Configure appropriately for production.

## Tech Stack

- Node.js
- Express.js
- CORS middleware
- dotenv for environment variables

---

Built with ❤️ for Kelly - The AI Skeptic Poet
