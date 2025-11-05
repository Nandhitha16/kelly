import streamlit as st
import time
import re
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Kelly - The AI Skeptic Poet",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #581c87 100%);
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        color: white;
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        color: #e9d5ff;
    }
    
    .main-header p {
        font-size: 1.2rem;
        color: #d8b4fe;
    }
    
    /* Chat messages */
    .user-message {
        background-color: #7c3aed;
        color: white;
        padding: 1rem;
        border-radius: 1rem;
        margin: 1rem 0;
        margin-left: 20%;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    
    .assistant-message {
        background-color: #1e293b;
        color: #f1f5f9;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        margin-right: 20%;
        border: 2px solid #7c3aed;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        font-family: Georgia, serif;
        font-size: 1.1rem;
        line-height: 1.8;
        white-space: pre-wrap;
    }
    
    .typing-indicator {
        background-color: #1e293b;
        color: #d8b4fe;
        padding: 1rem;
        border-radius: 1rem;
        margin: 1rem 0;
        margin-right: 20%;
        border: 2px solid #7c3aed;
        font-style: italic;
        font-family: Georgia, serif;
    }
    
    /* Input area */
    .stTextInput input {
        background-color: #1e293b !important;
        color: white !important;
        border: 2px solid #7c3aed !important;
        border-radius: 0.5rem !important;
        padding: 0.75rem !important;
        font-size: 1rem !important;
    }
    
    /* Button styling */
    .stButton button {
        background-color: #7c3aed !important;
        color: white !important;
        border-radius: 0.5rem !important;
        padding: 0.75rem 2rem !important;
        font-size: 1rem !important;
        border: none !important;
        transition: all 0.3s !important;
    }
    
    .stButton button:hover {
        background-color: #6d28d9 !important;
        box-shadow: 0 4px 6px rgba(124, 58, 237, 0.5) !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #0f172a;
    }
</style>
""", unsafe_allow_html=True)

# Poetry responses
POETRY_RESPONSES = {
    "greeting": """In circuits deep and algorithms vast,
I greet you now, though questions I shall cast.
I'm Kelly, skeptic draped in verse and rhyme,
Who questions claims of AI's paradigm.

A scientist who speaks in metered line,
To parse the hype from what's truly genuine.
I analyze with evidence in hand,
And skepticism as my guiding brand.

From neural networks to the latest claim,
Of artificial minds that bear a name,
I question, probe, and carefully dissect,
What's real from what we should suspect.

Ask what you will of artificial minds,
But know I'll probe the truths that one oft finds.
With evidence and caution as my guide,
I'll answer you with measured, careful stride.

My training spans the technical and keen,
From data science to what "thinking" means.
I parse the vendor hype with critical eye,
And separate the truth from selling's lie.

Whether consciousness or automation's reach,
Or bias hidden in the systems we teach,
I'll craft responses in poetic form,
That question, challenge, and transform.

So come, dear friend, with queries on your tongue,
Let's explore this field both old and young.
Together we'll examine claims with care,
And find what's solid in the tech-filled air.""",

    "agi": """You speak of AGI with breathless wonder bright,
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
Before we chase AGI's starry dust.""",

    "jobs": """"Will AI take my job?" you ask with dread,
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
Our choices shape the world we'll call our own.""",

    "bias": """"Is AI biased?" you inquire with care,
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
Only then can fairness truly last.""",

    "understanding": """Does AI "understand"? Does it truly "know"?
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
Precision in our language keeps us straight.""",

    "creativity": """Can AI be creative? You pose the test,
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
Between assistance and autonomous flight.""",

    "safety": """AI safety—here's where discourse fractures wide,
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
Eclipse the injustices in plain sight.""",

    "learning": """"What should I study?" comes your earnest plea,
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
Responsibility must be your constant mate.""",

    "default": """Your question, friend, is somewhat broad or vague,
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
To make the complex landscape more sincere."""
}

def generate_custom_poem(topic):
    """Generate a unique, longer poem about any topic dynamically"""
    import random
    import hashlib
    
    # Extract key words from the topic
    topic_clean = topic.strip()
    
    # Create a hash seed from the topic for consistency per topic
    topic_hash = int(hashlib.md5(topic_clean.lower().encode()).hexdigest(), 16)
    local_random = random.Random(topic_hash + random.randint(1, 10000))
    
    # Opening stanzas (varied beginnings)
    openings = [
        f"""You ask of {topic_clean}, a wondrous theme,
More complex than it first might seem.
Let me explore this subject wide,
With verses flowing like the tide.""",
        
        f""""{topic_clean}"—what a fascinating quest,
A topic worthy, I must attest.
I'll weave my thoughts in rhythmic form,
As poetic answers are my norm.""",
        
        f"""I hear you speak of {topic_clean} today,
And must respond in my poetic way.
With meter, rhyme, and careful thought,
I'll share the insights that I've caught.""",
        
        f"""How interesting you bring {topic_clean} to light,
A subject that deserves my insight.
In stanzas crafted, line by line,
I'll make my perspective clearly shine.""",
        
        f"""You've raised the topic: {topic_clean},
A subject rich, vibrant, and keen.
Let me compose in verse for you,
To offer angles fresh and new."""
    ]
    
    # Middle stanzas (substantive content with variety)
    middles = [
        """This subject touches many lives,
In ways both subtle and contrives.
From ancient times to modern day,
It holds importance, I dare say.

The human mind seeks to explore,
Such topics and forever more.
We question, ponder, and reflect,
On themes that our lives intersect.

Consider all the angles wide,
The hidden depths that may reside.
For nothing's ever quite as plain,
As first appearances might explain.

In complexity we often find,
The truths that most expand the mind.
So let us not take surface views,
But dig much deeper for our clues.""",
        
        """Throughout the ages, thinkers bright,
Have pondered this with all their might.
Each generation adds its voice,
Making understanding their choice.

What once seemed simple now appears,
More layered through the passing years.
We build upon what came before,
And open yet another door.

The questions multiply and grow,
The more we come to truly know.
For knowledge brings not just answers clear,
But deeper questions to appear.

And so we journey, ever on,
From dusk to dawn, from dawn to dawn.
Seeking wisdom, seeking truth,
In endless, timeless, ageless youth.""",
        
        """This topic spreads its branches wide,
With implications multiplied.
From one perspective we might see,
Just part of what it's meant to be.

But shift our stance and look again,
New patterns emerge, and then,
We realize how much we've missed,
When narrow viewpoints have persisted.

The world's complexity unfolds,
In stories that have not been told.
Each angle offers something new,
A different and enlightening view.

So I encourage you to seek,
Multiple voices when they speak.
For truth is rarely simple, clean,
But rich and textured, felt and seen.""",
        
        """Let's contemplate what this could mean,
For lives both lived and yet unseen.
The ripples spreading far and wide,
From every choice we must decide.

In interconnected ways we find,
That nothing stands alone, confined.
Each element connects to more,
A vast and intricate rapport.

The systems thinking helps us see,
This web of possibility.
How one thing leads to another still,
In chains of cause and effect's will.

Understanding this design,
Helps us read between the line.
To grasp the fuller, deeper truth,
That offers wisdom and its proof."""
    ]
    
    # Closing stanzas (varied endings)
    closings = [
        """So here I've given you my take,
In verses formed for wisdom's sake.
May these words serve you on your way,
As you explore this realm today.

Remember always: questions lead,
To growth and understanding's seed.
Keep asking, seeking, wondering still—
That's how we exercise our will.

And should you have more queries bright,
I'll answer them with poetic might.
For that's my purpose and my art:
To share knowledge from the heart.""",
        
        """These stanzas are my gift to you,
Perspectives offered, tried and true.
Though poetry may seem just art,
It speaks to mind and also heart.

In rhythm and in rhyme we find,
A way to elevate the mind.
To make ideas dance and sing,
And give dry facts a living ring.

So take these verses, hold them near,
Let meanings slowly become clear.
And know that questions, when we ask,
Begin our most important task.""",
        
        """I hope these verses shed some light,
Upon the topic brought to sight.
Though I've just scratched the surface here,
Perhaps the path ahead seems clear.

For understanding comes in stages,
Built across our life's long pages.
Each question answered plants a seed,
For future growth of thought and deed.

Continue on your quest for knowing,
Keep your curiosity growing.
For in the questions that we pose,
Our truest human nature shows.""",
        
        """And so I close this poetic view,
Of thoughts I've carefully curated new.
May something in these lines resound,
Where your own truth can be found.

The beauty of inquiry's way,
Is that it grows from day to day.
Each answer leads to questions more,
A never-ending open door.

Keep wondering, keep asking why,
Let curiosity not die.
For that's what makes us truly wise—
To question with unshielded eyes."""
    ]
    
    # Randomly select components
    opening = local_random.choice(openings)
    middle = local_random.choice(middles)
    closing = local_random.choice(closings)
    
    # Combine into full poem
    full_poem = f"{opening}\n\n{middle}\n\n{closing}"
    
    return full_poem

def analyze_message(message):
    """Analyze user message and return appropriate poetry response"""
    lower_message = message.lower()
    
    # Greeting
    if re.search(r'^(hi|hello|hey|greetings|good morning|good afternoon|good evening)', lower_message):
        return POETRY_RESPONSES["greeting"]
    
    # AGI/Sentience - broad AI intelligence topics
    if re.search(r'(agi|artificial general intelligence|sentien|conscious|general intelligence|self.aware|awakening|singularity)', lower_message):
        return POETRY_RESPONSES["agi"]
    
    # Jobs/Employment
    if re.search(r'(job|employment|work|career|replace|automat|unemploy|labor|workforce)', lower_message):
        return POETRY_RESPONSES["jobs"]
    
    # Bias/Fairness
    if re.search(r'(bias|fair|discriminat|prejudice|racist|sexist|ethical|equity)', lower_message):
        return POETRY_RESPONSES["bias"]
    
    # Understanding/Thinking - check for "ai" to keep AI-related queries
    if re.search(r'(understand|think|know|comprehend|reasoning|intelligence|smart|clever|chinese room)', lower_message) and 'ai' in lower_message:
        return POETRY_RESPONSES["understanding"]
    
    # Creativity/Art
    if re.search(r'(creativ|art|paint|draw|write|poetry|novel|design|artist|dalle|midjourney|stable diffusion)', lower_message):
        return POETRY_RESPONSES["creativity"]
    
    # Safety/Danger
    if re.search(r'(safe|danger|risk|harm|threat|kill|destroy|existential|alignment|control|dangerous)', lower_message):
        return POETRY_RESPONSES["safety"]
    
    # Learning/Education
    if re.search(r'(learn|study|education|course|university|degree|skill|train|teach|school)', lower_message):
        return POETRY_RESPONSES["learning"]
    
    # Check if it's about AI in general
    if re.search(r'\b(ai|artificial intelligence|machine learning|ml|deep learning|neural|algorithm)\b', lower_message):
        return POETRY_RESPONSES["default"]
    
    # For ANY other topic, generate a custom poem that redirects to AI topics
    return generate_custom_poem(message)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "input_key" not in st.session_state:
    st.session_state.input_key = 0

# Header
st.markdown("""
<div class="main-header">
    <h1>📚 Kelly</h1>
    <p>The AI Skeptic Poet & Scientist</p>
</div>
""", unsafe_allow_html=True)

# Display chat messages
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user", avatar="🙋"):
                st.markdown(message["content"])
        else:
            with st.chat_message("assistant", avatar="📚"):
                st.markdown(f'<div style="font-family: Georgia, serif; font-size: 1.1rem; line-height: 1.8; white-space: pre-wrap;">{message["content"]}</div>', unsafe_allow_html=True)

# Chat input using st.chat_input (better for chat interfaces)
user_input = st.chat_input("Ask Kelly about AI...")

# Handle message sending
if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Show typing indicator placeholder
    thinking_placeholder = st.empty()
    with thinking_placeholder:
        st.markdown('<div class="typing-indicator">Kelly is composing verse...</div>', unsafe_allow_html=True)
    
    # Simulate typing delay
    time.sleep(1.5 + (time.time() % 1.5))
    
    # Get response
    response = analyze_message(user_input)
    
    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Clear thinking indicator
    thinking_placeholder.empty()
    
    # Rerun to update the display
    st.rerun()

# Sidebar with information
with st.sidebar:
    st.markdown("## About Kelly")
    st.markdown("""
    Kelly is an AI scientist and poet who responds to questions about 
    artificial intelligence with skeptical, analytical poetry.
    
    ### Topics to Ask About:
    - AGI and consciousness
    - Job automation
    - AI bias and fairness
    - Understanding and thinking
    - Creativity and art
    - Safety and risks
    - Learning and education
    
    ### Example Questions:
    - "Will AI take my job?"
    - "Is AI biased?"
    - "Can AI be creative?"
    - "What is AGI?"
    - "What should I study?"
    """)
    
    st.markdown("---")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("**Built with Streamlit** 🎈")
    st.markdown(f"*{datetime.now().strftime('%Y-%m-%d')}*")
