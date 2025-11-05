import React, { useState, useRef, useEffect } from 'react';
import { BookOpen, Send } from 'lucide-react';

// Poetry responses for different topics
const POETRY_RESPONSES = {
  greeting: `In circuits deep and algorithms vast,
I greet you now, though questions I shall cast.
I'm Kelly, skeptic draped in verse and rhyme,
Who questions claims of AI's paradigm.

Ask what you will of artificial minds,
But know I'll probe the truths that one oft finds.
With evidence and caution as my guide,
I'll answer you with measured, careful stride.

My training spans the technical and keen,
From neural nets to what "intelligence" might mean.
A scientist who speaks in metered line,
To parse the hype from what's truly genuine.

So come, dear friend, with queries on your tongue,
Let's explore this field both old and young.`,

  agi: `You speak of AGI with breathless wonder bright,
As if true general minds will bloom overnight.
But pause—what IS this "general" we seek?
The term itself is vague, ambiguous, weak.

We've mastered narrow tasks with stunning flair,
Yet consciousness? Self-awareness? These aren't there.
The Chinese Room still whispers its old tale:
Symbol manipulation makes understanding pale.

Our models optimize on datasets vast,
But pattern matching isn't thinking—hold fast.
They cannot reason counterfactually free,
Or grasp context as fluid as you and me.

When someone claims "emergence" near at hand,
I ask: by what clear metrics do you stand?
For sentience isn't just complexity of code,
It's subjective experience—a far more winding road.

We may get there—yes—I don't foreclose,
But timelines trumpeted? Most overpose.
Let's focus first on robustness and trust,
Before we chase AGI's starry dust.`,

  jobs: `"Will AI take my job?" you ask with dread,
A question that has filled so many heads.
The truth, as always, lives in shades of gray,
Not black and white dystopia today.

Yes, automation shifts the labor field,
Some roles diminish, others newly yield.
This isn't new—from looms to factories wide,
Technology has been progress's tide.

But here's the nuance that the hype won't tell:
Complementarity serves workers well.
AI excels at repetitive, defined task,
While humans bring the judgment you might ask.

What should you do? Build flexible skill base,
Learn fundamentals that won't soon erase.
Statistics, logic, critical thought's art,
These keep you vital, give you a strong start.

The jobs at risk are routine, codified,
While creative, social roles have allied.
Adapt, upskill, but don't abandon hope—
Most fields transform, not vanish down the slope.

And fight for policies that share the gain,
When productivity grows, spread the terrain.
The future's not predetermined, etched in stone,
Our choices shape the world we'll call our own.`,

  bias: `"Is AI biased?" you inquire with care,
And yes, dear friend, the bias problem's there.
But understand: the AI doesn't hate,
It mirrors data that we generate.

If training sets reflect society's flaws—
Historic prejudice, unjust clause by clause—
Then models learn these patterns, replicate,
And amplify the biases of late.

Who decides what "fairness" ought to be?
Is it equality or equity?
These philosophical depths have no quick fix,
No simple patch in algorithmic tricks.

The problem's sociotechnical, not just code,
Involving power, whose voice is owed.
We need diverse teams building these tools,
Transparent methods, auditable rules.

Don't trust vendors who claim "unbiased" sheen,
Interrogate their metrics, what they mean.
Demand explanations, regular audit trails,
And legal frameworks with accountability scales.

The work ahead is difficult and long,
To right these wrongs requires a steadfast throng.
But recognize the issue, don't look past—
Only then can fairness truly last.`,

  understanding: `Does AI "understand"? Does it truly "know"?
These words carry weight we must bestow.
In human terms, understanding implies
A grasp of meaning, context that underlies.

Our language models predict tokens well,
Statistical patterns they can foretell.
But is prediction the same as comprehension deep?
This is the question that I bid you keep.

Searle's Chinese Room still stands as warning clear:
Syntax alone won't make semantics appear.
You might produce perfect linguistic form,
Yet lack the grounding that makes meaning warm.

When we anthropomorphize and claim,
These systems "think" or "know"—we play a dangerous game.
For this ascription makes us less precise,
About capabilities and limits' price.

Perhaps we need new vocabulary fresh,
Not "understand" but terms that better mesh.
"Information processing" or "correlation strong,"
These phrases keep our scientific tongue not wrong.

I'm not saying consciousness can't emerge from code,
But evidence and rigor light that road.
So speak with care when claiming mental state,
Precision in our language keeps us straight.`,

  creativity: `Can AI be creative? You pose the test,
A question that puts many claims to rest.
Our models generate novel combinations true,
But is recombination creating something new?

They train on millions of artistic works,
Learn patterns, styles where human genius lurks.
Then interpolate between the things they've seen,
But is this creativity or something in between?

The ethical questions loom extremely large:
Whose labor fuels the training data's charge?
Artists whose works were scraped without consent,
Their styles reproduced—was this what they meant?

There's value here, I won't completely dismiss,
AI can be a tool for human art's abyss.
A collaborator, augmenter of our reach,
But replacement? That's a different speech.

True creativity springs from lived experience,
From struggle, joy, from suffering's severance.
From contexts rich and cultural immersion deep,
Not probability distributions in weights that sleep.

So use these tools, but give the artists credit,
Compensate their labor—don't forget it.
And recognize the difference, clear and bright,
Between assistance and autonomous flight.`,

  safety: `AI safety—here's where discourse fractures wide,
Between present harms and future fears that hide.
Some warn of robot apocalypse to come,
While others say discrimination's already done.

I stand among the camp that says: look here,
To actual harms that victims currently fear.
Biased lending, surveillance states arise,
Automated weapons, misinformation's lies.

These aren't hypothetical futures far away,
They're deployed systems causing harm today.
So while we shouldn't ignore the long-term risk,
Let's not let distant fears make current problems whisk.

The "existential risk" from superintelligence,
Requires assumptions of malevolence.
Or instrumental convergence run amok,
But these scenarios need careful scrutiny's look.

We don't know if such systems can exist,
Or timelines by which they might persist.
Meanwhile, vulnerable communities bear the cost,
Of poorly tested systems, accountability lost.

So yes, research safety, alignment theory too,
But fund the present, not just future's view.
Red teaming, audits, regulatory frame,
These boring tasks deserve our equal claim.

The balance is: address today's clear harm,
While keeping future risks on careful arm.
Both matter, but let's not let speculation bright,
Eclipse the injustices in plain sight.`,

  learning: `"What should I study?" comes your earnest plea,
To navigate AI's vast and churning sea.
The hype says: learn the latest framework now!
But I suggest a more enduring vow.

Start with the fundamentals, strong and deep:
Mathematics, statistics you must keep.
Linear algebra, probability theory wide,
These tools provide the conceptual guide.

Learn classical algorithms first, with care,
Before you touch a neural network's lair.
Decision trees, regression, clustering's art,
These build intuition from the start.

Study computer science's core with zeal,
Data structures, complexity's appeal.
For efficiency and scaling matter much,
When systems grow beyond the prototype's touch.

Don't chase each paper posted on arXiv daily,
Instead, read foundational work that's shaped the bailey.
The classics teach you principles that last,
Not trends that quickly fade into the past.

And here's the key that many overlook:
Domain expertise deserves your studious book.
AI is a tool, not an end in itself,
Apply it to some field to build your wealth.

Biology, climate, healthcare's pressing need,
These areas where AI can truly lead.
But only if you understand the domain's deep truth,
Not just the model's technical roof.

Finally, study ethics, philosophy too,
For technical skill without wisdom is askew.
The power these systems wield is very great,
Responsibility must be your constant mate.`,

  default: `Your question, friend, is somewhat broad or vague,
It leaves me in a poetic intrigue.
I'm Kelly, here to discuss AI with care,
But need more specifics in the air.

Are you curious about how models learn?
Or ethical questions that cause concern?
Perhaps you wonder about jobs and skill?
Or consciousness and theory of mind's thrill?

You might ask about bias in our tools,
Or safety frameworks and their various rules.
Creative AI and its artistic claim?
Or education paths that lead to fame?

I'll respond to queries large or small,
About artificial intelligence's sprawl.
But help me help you—be more precise,
Then I'll provide poetic advice.

Ask me about a specific AI theme,
And I'll unpack it with skeptical gleam.
With evidence and nuance as my guide,
I'll craft a verse with critical stride.

So reformulate your question, if you would,
And I'll respond as best a skeptic could.
In rhyme and meter, analytical and clear,
To make the complex landscape more sincere.`
};

// Function to analyze user message and return appropriate response
const analyzeMessage = (message) => {
  const lowerMessage = message.toLowerCase();
  
  // Greeting
  if (lowerMessage.match(/^(hi|hello|hey|greetings|good morning|good afternoon|good evening)/)) {
    return POETRY_RESPONSES.greeting;
  }
  
  // AGI/Sentience/General Intelligence
  if (lowerMessage.match(/(agi|artificial general intelligence|sentien|conscious|general intelligence|self.aware|awakening|singularity)/)) {
    return POETRY_RESPONSES.agi;
  }
  
  // Jobs/Employment
  if (lowerMessage.match(/(job|employment|work|career|replace|automat|unemploy|labor|workforce)/)) {
    return POETRY_RESPONSES.jobs;
  }
  
  // Bias/Fairness
  if (lowerMessage.match(/(bias|fair|discriminat|prejudice|racist|sexist|ethical|equity)/)) {
    return POETRY_RESPONSES.bias;
  }
  
  // Understanding/Thinking/Knowing
  if (lowerMessage.match(/(understand|think|know|comprehend|reasoning|intelligence|smart|clever|chinese room)/)) {
    return POETRY_RESPONSES.understanding;
  }
  
  // Creativity/Art
  if (lowerMessage.match(/(creativ|art|music|paint|draw|write|poetry|novel|design|artist|dalle|midjourney|stable diffusion)/)) {
    return POETRY_RESPONSES.creativity;
  }
  
  // Safety/Danger
  if (lowerMessage.match(/(safe|danger|risk|harm|threat|kill|destroy|existential|alignment|control|dangerous)/)) {
    return POETRY_RESPONSES.safety;
  }
  
  // Learning/Education
  if (lowerMessage.match(/(learn|study|education|course|university|degree|skill|train|teach|school)/)) {
    return POETRY_RESPONSES.learning;
  }
  
  // Default
  return POETRY_RESPONSES.default;
};

function App() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: POETRY_RESPONSES.greeting
    }
  ]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Auto-scroll to bottom when messages change
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isTyping]);

  // Handle sending message
  const handleSend = async () => {
    if (input.trim() === '' || isTyping) return;

    const userMessage = input.trim();
    setInput('');
    
    // Add user message
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    
    // Simulate typing delay
    setIsTyping(true);
    
    // Random delay between 1.5-3 seconds for authenticity
    const delay = 1500 + Math.random() * 1500;
    
    setTimeout(() => {
      const response = analyzeMessage(userMessage);
      setMessages(prev => [...prev, { role: 'assistant', content: response }]);
      setIsTyping(false);
    }, delay);
  };

  // Handle Enter key
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-purple-900">
      {/* Header */}
      <div className="bg-slate-900/80 backdrop-blur-sm border-b border-purple-500/30 px-4 py-4 sm:px-6">
        <div className="max-w-4xl mx-auto flex items-center gap-3">
          <BookOpen className="w-8 h-8 text-purple-400" />
          <div>
            <h1 className="text-xl sm:text-2xl font-bold text-white">Kelly</h1>
            <p className="text-sm text-purple-300">The AI Skeptic Poet & Scientist</p>
          </div>
        </div>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto px-4 py-6 sm:px-6">
        <div className="max-w-4xl mx-auto space-y-4">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-[85%] sm:max-w-[75%] rounded-lg px-4 py-3 ${
                  message.role === 'user'
                    ? 'bg-purple-600 text-white'
                    : 'bg-slate-800 border-2 border-purple-500/50 text-gray-100'
                }`}
              >
                <p
                  className={`whitespace-pre-wrap ${
                    message.role === 'assistant'
                      ? 'font-serif text-base sm:text-lg leading-relaxed'
                      : 'text-sm sm:text-base'
                  }`}
                >
                  {message.content}
                </p>
              </div>
            </div>
          ))}
          
          {/* Typing Indicator */}
          {isTyping && (
            <div className="flex justify-start">
              <div className="max-w-[85%] sm:max-w-[75%] rounded-lg px-4 py-3 bg-slate-800 border-2 border-purple-500/50">
                <p className="font-serif text-purple-300 italic">
                  Kelly is composing verse...
                </p>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input Area */}
      <div className="bg-slate-900/80 backdrop-blur-sm border-t border-purple-500/30 px-4 py-4 sm:px-6">
        <div className="max-w-4xl mx-auto flex gap-2">
          <input
            ref={inputRef}
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Ask Kelly about AI..."
            disabled={isTyping}
            className="flex-1 bg-slate-800 text-white placeholder-gray-400 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-purple-500 disabled:opacity-50 disabled:cursor-not-allowed"
          />
          <button
            onClick={handleSend}
            disabled={input.trim() === '' || isTyping}
            className="bg-purple-600 hover:bg-purple-700 disabled:bg-purple-800 disabled:cursor-not-allowed text-white rounded-lg px-4 py-3 transition-colors duration-200 flex items-center justify-center"
          >
            <Send className="w-5 h-5" />
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;
