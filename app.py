import streamlit as st
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(page_title="Be My Valentine?", page_icon="❤️", layout="centered")

# ---------------------------------------------------------
# 1. STATE MANAGEMENT
# ---------------------------------------------------------
if 'page' not in st.session_state:
    st.session_state.page = 'landing'  # Options: 'landing', 'question', 'celebration'

def next_page():
    st.session_state.page = 'question'
    st.rerun()

def celebrate():
    st.session_state.page = 'celebration'
    st.rerun()

def restart():
    st.session_state.page = 'landing'
    st.rerun()

# ---------------------------------------------------------
# 2. LANDING PAGE
# ---------------------------------------------------------
def show_landing():
    st.markdown("""
    <style>
    .landing-title {
        text-align: center;
        color: #ff4b4b;
        font-size: 3em;
        margin-top: 50px;
        animation: fadeIn 2s;
    }
    .landing-subtitle {
        text-align: center;
        color: #555;
        font-size: 1.5em;
        margin-bottom: 50px;
        animation: fadeIn 3s;
    }
    @keyframes fadeIn {
        0% { opacity: 0; }
        100% { opacity: 1; }
    }
    </style>
    
    <div class="landing-title">💌 Suspicious Delivery for Zorli!</div>
    <div class="landing-subtitle">WHAT?! You have received a love letter... 😳😳</div>
    """, unsafe_allow_html=True)
    
    # We use columns to center the button perfectly
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Open the Letter ✉️", use_container_width=True):
            next_page()

# ---------------------------------------------------------
# 3. QUESTION PAGE (The Moving Button)
# ---------------------------------------------------------
def show_question():
    st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>Will you be my Valentine? 🌹</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2em;'>Please say yes... 🥺</p>", unsafe_allow_html=True)
    
    st.write("##")

    col1, col2 = st.columns([1, 1]) 

    with col1:
        # Standard Streamlit YES button
        if st.button("YES! 😍", use_container_width=True):
            celebrate()

    with col2:
        # The NO button logic (HTML/JS)
        components.html(
            """
            <!DOCTYPE html>
            <html>
            <head>
            <style>
                body { margin: 0; padding: 0; background-color: transparent; font-family: sans-serif; overflow: hidden; }
                .container { position: relative; width: 100%; height: 400px; }
                button {
                    padding: 0.5rem 1rem;
                    background-color: white;
                    color: #ff4b4b;
                    border: 1px solid #ff4b4b;
                    border-radius: 0.5rem;
                    font-size: 16px;
                    font-weight: 600;
                    cursor: pointer;
                    position: absolute;
                    /* Align with Streamlit button (approx 28px down) */
                    top: 28px; 
                    left: 0; right: 0; margin: auto; /* Center horizontally */
                    width: 100px; 
                    transition: all 0.1s ease;
                    z-index: 10;
                }
                button:hover { background-color: #ffeaea; }
                #message {
                    color: #ff4b4b; font-weight: bold; font-size: 14px;
                    height: 20px; position: absolute; top: 0; width: 100%;
                    text-align: center; transition: opacity 0.3s;
                }
            </style>
            </head>
            <body>
                <div class="container">
                    <div id="message"></div>
                    <button id="no-btn">No 😢</button>
                </div>
                <script>
                    const noBtn = document.getElementById('no-btn');
                    const msgDiv = document.getElementById('message');
                    const container = document.querySelector('.container');
                    const phrases = ["Not today!", "Too slow!", "Nice try!", "Can't catch me!", "Oops, missed!", "Nope!", "Try again!"];
                    let scale = 1.0;

                    noBtn.addEventListener('mouseover', moveButton);
                    noBtn.addEventListener('click', () => {
                        scale *= 0.5; 
                        noBtn.style.transform = `scale(${scale})`;
                        msgDiv.innerText = "Ouch! That tickles! (Still No)";
                        moveButton(); 
                    });

                    function moveButton() {
                        const containerRect = container.getBoundingClientRect();
                        const btnRect = noBtn.getBoundingClientRect();
                        const maxX = containerRect.width - btnRect.width;
                        const maxY = containerRect.height - btnRect.height;
                        const randomX = Math.floor(Math.random() * maxX);
                        const randomY = Math.floor(Math.random() * maxY);
                        noBtn.style.left = randomX + 'px';
                        noBtn.style.top = randomY + 'px';
                        msgDiv.innerText = phrases[Math.floor(Math.random() * phrases.length)];
                    }
                </script>
            </body>
            </html>
            """,
            height=400, 
        )

# ---------------------------------------------------------
# 4. CELEBRATION PAGE
# ---------------------------------------------------------
def show_celebration():
    st.balloons()
    
    st.markdown("""
    <style>
    .celebration {
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 50px;
        border-radius: 10px;
        color: white;
        margin: 20px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        animation: popIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    @keyframes popIn {
        0% { transform: scale(0.5); opacity: 0; }
        100% { transform: scale(1); opacity: 1; }
    }
    </style>
    <div class="celebration">
        <h1 style='color: white; margin-bottom: 20px;'>💕 Yay! Great choice! 💕</h1>
        <p style="font-size: 1.5em; margin: 15px 0;">I knew you would say yes!</p>
        <p style="font-size: 1.2em; margin: 10px 0;">Let's enjoy saturday evening together... 😏😎</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Confetti Logic
    components.html("""
    <script>
    const colors = ['#FF1461', '#18FF92', '#5A87FF', '#FBF38C', '#FF8C00'];
    const confettiCount = 100;
    
    for (let i = 0; i < confettiCount; i++) {
        const confetti = document.createElement('div');
        confetti.style.position = 'fixed';
        confetti.style.left = Math.random() * window.innerWidth + 'px';
        confetti.style.top = '-10px';
        confetti.style.width = (Math.random() * 10 + 5) + 'px';
        confetti.style.height = (Math.random() * 10 + 5) + 'px';
        confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
        confetti.style.borderRadius = Math.random() > 0.5 ? '50%' : '0';
        confetti.style.animation = 'fall ' + (Math.random() * 2 + 2) + 's ease-in forwards';
        document.body.appendChild(confetti);
    }
    const style = document.createElement('style');
    style.textContent = `@keyframes fall { to { transform: translateY(100vh) rotateZ(360deg); opacity: 0; } }`;
    document.head.appendChild(style);
    </script>
    """, height=0)

    st.write("##")
    st.markdown("""
    <div style="display: flex; justify-content: center; gap: 20px; font-size: 3em;">
        <span>😘</span><span>💋</span><span>👩‍❤️‍💋‍👨</span><span>❤️</span>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Start Over", use_container_width=True):
        restart()

# ---------------------------------------------------------
# 5. MAIN ROUTER
# ---------------------------------------------------------
if st.session_state.page == 'landing':
    show_landing()
elif st.session_state.page == 'question':
    show_question()
elif st.session_state.page == 'celebration':
    show_celebration()