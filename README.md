# Kelly - The AI Skeptic Poet
## Complete Full-Stack Application

A conversational AI chatbot named Kelly who responds to questions about artificial intelligence in poetic form. Kelly is an AI scientist and poet who provides skeptical, analytical, and evidence-based perspectives on AI topics.

## 🏗️ Project Structure

```
kelly/
├── backend/                 # Node.js/Express API server
│   ├── server.js           # Main server file
│   ├── responses.js        # Poetry responses and logic
│   ├── package.json        # Backend dependencies
│   ├── .env                # Environment variables
│   └── README.md           # Backend documentation
│
├── src/                    # React frontend (for full dev setup)
│   ├── App.jsx            # Main React component
│   ├── main.jsx           # React entry point
│   └── index.css          # Tailwind CSS
│
├── kelly-standalone.html   # Standalone HTML version (no install needed)
├── start-backend.ps1      # Backend setup & start script
├── test-backend.ps1       # API testing script
└── package.json           # Frontend dependencies
```

## 🚀 Quick Start Options

### Option 1: Backend API Only

**Install Node.js first** from https://nodejs.org/ (LTS version), then:

```powershell
# Run the automated setup script
.\start-backend.ps1
```

This will:
- Check for Node.js
- Install dependencies
- Start the backend server on port 3001

**Or manually:**
```powershell
cd backend
npm install
npm start
```

### Option 2: Standalone HTML (No Backend)

Simply open `kelly-standalone.html` in your browser - works immediately!

### Option 3: Full Stack Development

**Backend:**
```powershell
cd backend
npm install
npm start
```

**Frontend (in a new terminal):**
```powershell
npm install
npm run dev
```

## 🧪 Testing the Backend

Run the test script to verify all API endpoints:

```powershell
.\test-backend.ps1
```

Or test manually:

```powershell
# Health check
Invoke-RestMethod -Uri http://localhost:3001/api/health

# Send a message
$body = @{ message = "Will AI take my job?" } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:3001/api/chat -Method Post -Body $body -ContentType "application/json"
```

## 📡 Backend API Endpoints

- `GET /api/health` - Health check
- `GET /api/greeting` - Get Kelly's greeting
- `POST /api/chat` - Send message, get response
- `GET /api/topics` - List all topics
- `GET /api/poem/:topic` - Get specific poem

## ✨ Features

- **9 Pre-written Poems** covering all major AI topics
- **Smart Topic Detection** - Analyzes messages with regex patterns
- **Simulated Typing Delay** - Authentic chat experience (1.5-3s)
- **Beautiful UI** - Dark theme with purple/slate gradient
- **Responsive Design** - Works on mobile and desktop
- **RESTful API** - Clean backend architecture
- **CORS Enabled** - Ready for frontend integration

## 🎭 Poetry Topics

Kelly responds with unique poems about:
1. **Greeting** - Welcoming introduction
2. **AGI/Sentience** - Questions about consciousness
3. **Job Replacement** - Automation and employment
4. **AI Bias** - Fairness and discrimination
5. **Understanding** - Does AI truly understand?
6. **Creativity** - AI art and originality
7. **Safety** - Present harms vs future risks
8. **Learning** - How to study AI
9. **Default** - Asks for clarification

## 💬 Example Questions to Ask Kelly

- "Hello Kelly"
- "Will AI take my job?"
- "Is AI biased?"
- "Can AI be creative?"
- "What is AGI?"
- "Is AI dangerous?"
- "What should I study to learn AI?"
- "Does AI really understand?"

## 🛠️ Tech Stack

**Backend:**
- Node.js
- Express.js
- CORS middleware
- dotenv

**Frontend:**
- React 18
- Vite
- Tailwind CSS
- Lucide React (icons)

## 📝 Prerequisites

- **Node.js** (v18 or higher) - Download from https://nodejs.org/
- npm (comes with Node.js)
- PowerShell (for Windows scripts)

## 🔧 Configuration

Backend configuration in `backend/.env`:
```env
PORT=3001
NODE_ENV=development
```

## 📖 Documentation

- [Backend API Documentation](backend/README.md)
- [Quick Start Guide](QUICKSTART.md)
- [How to Run](HOW-TO-RUN.md)

## 🎯 What Makes Kelly Special

- **Skeptical Perspective** - Questions AI hype with evidence-based analysis
- **Poetic Form** - All responses in rhyming verse with meter
- **Educational** - References philosophy (Chinese Room), ethics, real issues
- **Professional Tone** - Academic yet accessible
- **Nuanced Views** - Avoids both hype and doom, presents balanced perspectives

## 🚦 Current Status

✅ Backend API - **COMPLETE**
- All endpoints implemented
- Poetry responses for 9 topics
- Error handling and logging
- CORS enabled
- Request validation

✅ Standalone HTML - **COMPLETE**
- Fully functional without backend
- All poems included
- Beautiful UI

✅ React Frontend - **COMPLETE**
- Ready for development
- Needs npm install

## 📄 License

MIT

---

**Built with ❤️ for thoughtful AI discourse** 🎭📚✨

Enjoy conversing with Kelly - The AI Skeptic Poet!
