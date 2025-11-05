# Quick Start Guide for Kelly - The AI Skeptic Poet

## Prerequisites

You need Node.js installed on your system. If you don't have it:

1. Download Node.js from: https://nodejs.org/ (get the LTS version)
2. Install it (this will also install npm)
3. Restart your terminal/PowerShell

## Installation Steps

Once Node.js is installed, open PowerShell in the project directory and run:

```powershell
npm install
```

This will install all dependencies (React, Vite, Tailwind CSS, Lucide React, etc.)

## Running the Application

After installation completes, start the development server:

```powershell
npm run dev
```

The application will automatically open in your default browser at `http://localhost:3000`

## What You'll See

- A beautiful dark-themed chat interface with purple/slate colors
- Kelly's welcoming poem as the first message
- An input box at the bottom to type your questions
- Kelly will respond to your AI questions with thoughtful, skeptical poetry

## Example Questions to Try

- "Hello Kelly"
- "Will AI take my job?"
- "Is AI biased?"
- "Can AI be truly creative?"
- "What is AGI?"
- "Is AI dangerous?"
- "What should I study to learn AI?"
- "Does AI really understand?"

## Project Structure

```
kelly/
├── src/
│   ├── App.jsx          # Main chatbot component with all poetry responses
│   ├── main.jsx         # React entry point
│   └── index.css        # Tailwind CSS imports
├── index.html           # HTML template
├── package.json         # Dependencies and scripts
├── vite.config.js       # Vite configuration
├── tailwind.config.js   # Tailwind CSS configuration
└── postcss.config.js    # PostCSS configuration
```

## Features Implemented

✅ Chat interface with message history
✅ 8 unique poetry responses for different AI topics
✅ Greeting poem when users say hello
✅ Default poem for unclear questions
✅ Simulated typing delay (1.5-3 seconds)
✅ "Kelly is composing verse..." typing indicator
✅ Auto-scroll to newest messages
✅ Enter key to send messages
✅ Disabled send button when input is empty
✅ Responsive design (mobile & desktop)
✅ Dark theme with purple/slate gradient
✅ User messages: purple background, right-aligned
✅ Kelly messages: slate background with purple border, left-aligned, serif font
✅ Header with book icon and subtitle
✅ Professional, skeptical, analytical tone in all poems
✅ 4-6 stanzas per poem with rhyming schemes
✅ Evidence-based and nuanced perspectives

## Building for Production

To create a production build:

```powershell
npm run build
```

The optimized files will be in the `dist` folder, ready for deployment.

## Troubleshooting

**If npm is not recognized:**
- Install Node.js from https://nodejs.org/
- Restart your terminal after installation

**If the app doesn't start:**
- Make sure all dependencies installed successfully
- Check that port 3000 is available
- Try running `npm run dev` again

**If styles don't load:**
- The Tailwind CSS warnings in the editor are normal
- Styles will work correctly when the app runs

Enjoy chatting with Kelly! 🎭📚
