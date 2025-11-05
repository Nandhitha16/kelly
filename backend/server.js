import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import { analyzeMessage, POETRY_RESPONSES } from './responses.js';

// Load environment variables
dotenv.config();

const app = express();
const PORT = process.env.PORT || 3001;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Request logging middleware
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
  next();
});

// Routes

// Health check endpoint
app.get('/api/health', (req, res) => {
  res.json({
    status: 'ok',
    message: 'Kelly backend is running',
    timestamp: new Date().toISOString()
  });
});

// Get initial greeting
app.get('/api/greeting', (req, res) => {
  res.json({
    role: 'assistant',
    content: POETRY_RESPONSES.greeting,
    timestamp: new Date().toISOString()
  });
});

// Chat endpoint - Process user message and return Kelly's response
app.post('/api/chat', async (req, res) => {
  try {
    const { message } = req.body;

    // Validate input
    if (!message || typeof message !== 'string' || message.trim() === '') {
      return res.status(400).json({
        error: 'Invalid message',
        message: 'Message must be a non-empty string'
      });
    }

    // Simulate processing delay (1.5-3 seconds)
    const delay = 1500 + Math.random() * 1500;
    await new Promise(resolve => setTimeout(resolve, delay));

    // Analyze message and get appropriate response
    const response = analyzeMessage(message);

    res.json({
      role: 'assistant',
      content: response,
      timestamp: new Date().toISOString(),
      messageReceived: message
    });

  } catch (error) {
    console.error('Error processing chat:', error);
    res.status(500).json({
      error: 'Internal server error',
      message: 'An error occurred while processing your message'
    });
  }
});

// Get all available poetry topics
app.get('/api/topics', (req, res) => {
  res.json({
    topics: [
      { id: 'greeting', name: 'Greeting', description: 'Welcome message' },
      { id: 'agi', name: 'AGI/Sentience', description: 'Artificial General Intelligence and consciousness' },
      { id: 'jobs', name: 'Jobs/Employment', description: 'AI impact on work and careers' },
      { id: 'bias', name: 'Bias/Fairness', description: 'AI bias and ethical considerations' },
      { id: 'understanding', name: 'Understanding', description: 'Does AI truly understand?' },
      { id: 'creativity', name: 'Creativity/Art', description: 'AI and creative expression' },
      { id: 'safety', name: 'Safety/Danger', description: 'AI risks and safety concerns' },
      { id: 'learning', name: 'Learning/Education', description: 'How to learn AI' }
    ]
  });
});

// Get specific poem by topic
app.get('/api/poem/:topic', (req, res) => {
  const { topic } = req.params;
  
  if (POETRY_RESPONSES[topic]) {
    res.json({
      topic,
      content: POETRY_RESPONSES[topic],
      timestamp: new Date().toISOString()
    });
  } else {
    res.status(404).json({
      error: 'Topic not found',
      message: `No poem found for topic: ${topic}`,
      availableTopics: Object.keys(POETRY_RESPONSES)
    });
  }
});

// 404 handler
app.use((req, res) => {
  res.status(404).json({
    error: 'Not found',
    message: `Route ${req.method} ${req.path} not found`,
    availableEndpoints: [
      'GET /api/health',
      'GET /api/greeting',
      'POST /api/chat',
      'GET /api/topics',
      'GET /api/poem/:topic'
    ]
  });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error('Error:', err);
  res.status(err.status || 500).json({
    error: err.message || 'Internal server error',
    ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
  });
});

// Start server
app.listen(PORT, () => {
  console.log('╔════════════════════════════════════════════╗');
  console.log('║   Kelly - The AI Skeptic Poet Backend     ║');
  console.log('╚════════════════════════════════════════════╝');
  console.log('');
  console.log(`🚀 Server running on port ${PORT}`);
  console.log(`📍 http://localhost:${PORT}`);
  console.log('');
  console.log('Available endpoints:');
  console.log(`  GET  /api/health        - Health check`);
  console.log(`  GET  /api/greeting      - Get initial greeting`);
  console.log(`  POST /api/chat          - Send message to Kelly`);
  console.log(`  GET  /api/topics        - Get all topics`);
  console.log(`  GET  /api/poem/:topic   - Get specific poem`);
  console.log('');
  console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);
  console.log('');
  console.log('Press Ctrl+C to stop the server');
  console.log('═══════════════════════════════════════════════');
});

export default app;
