import streamlit as st

# Initialize game state
if 'num_teams' not in st.session_state:
    st.session_state.num_teams = None
if 'team_names' not in st.session_state:
    st.session_state.team_names = []
if 'team_scores' not in st.session_state:
    st.session_state.team_scores = {}
if 'answered' not in st.session_state:
    st.session_state.answered = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'show_answer' not in st.session_state:
    st.session_state.show_answer = False
if 'setup_step' not in st.session_state:
    st.session_state.setup_step = 1

# Categories and questions
categories = ["General Knowledge 1", "General Knowledge 2", "Science", "Geography", "History"]

questions = [
    # Row 1 - 100 points
    {"points": 100, "category": 0, "question": "This planet is known as the 'Red Planet.'", "answer": "What is Mars?"},
    {"points": 100, "category": 1, "question": "This animal is known as the 'King of the Jungle.'", "answer": "What is a lion?"},
    {"points": 100, "category": 2, "question": "This continent is the largest in the world.", "answer": "What is Asia?"},
    {"points": 100, "category": 3, "question": "This ocean is the biggest on Earth.", "answer": "What is the Pacific Ocean?"},
    {"points": 100, "category": 4, "question": "This country invented pizza.", "answer": "What is Italy?"},
    # Row 2 - 200 points
    {"points": 200, "category": 0, "question": "This city is the capital of Japan.", "answer": "What is Tokyo?"},
    {"points": 200, "category": 1, "question": "This instrument has black and white keys.", "answer": "What is a piano?"},
    {"points": 200, "category": 2, "question": "This famous painting shows a woman with a mysterious smile.", "answer": "What is the Mona Lisa?"},
    {"points": 200, "category": 3, "question": "This gas do plants use to make food?", "answer": "What is carbon dioxide?"},
    {"points": 200, "category": 4, "question": "This scientist developed the theory of relativity.", "answer": "Who is Albert Einstein?"},
    # Row 3 - 300 points
    {"points": 300, "category": 0, "question": "This river is the longest in the world.", "answer": "What is the Nile?"},
    {"points": 300, "category": 1, "question": "This country has the largest population in the world.", "answer": "What is China?"},
    {"points": 300, "category": 2, "question": "This metal is liquid at room temperature.", "answer": "What is mercury?"},
    {"points": 300, "category": 3, "question": "This language has the most native speakers globally.", "answer": "What is Mandarin Chinese?"},
    {"points": 300, "category": 4, "question": "This planet is closest to the Sun.", "answer": "What is Mercury?"},
    # Row 4 - 400 points
    {"points": 400, "category": 0, "question": "This war was fought between the North and the South regions of the United States.", "answer": "What is the American Civil War?"},
    {"points": 400, "category": 1, "question": "This scientist discovered gravity after observing a falling apple.", "answer": "Who is Isaac Newton?"},
    {"points": 400, "category": 2, "question": "This European city is known for its canals and gondolas.", "answer": "What is Venice?"},
    {"points": 400, "category": 3, "question": "This continent has the most countries.", "answer": "What is Africa?"},
    {"points": 400, "category": 4, "question": "This element has the chemical symbol 'O.'", "answer": "What is oxygen?"},
    # Row 5 - 500 points
    {"points": 500, "category": 0, "question": "This ancient wonder was located in Babylon and may have never truly existed.", "answer": "What are the Hanging Gardens?"},
    {"points": 500, "category": 1, "question": "This country is both in Europe and Asia.", "answer": "What is Turkey?"},
    {"points": 500, "category": 2, "question": "This scientist proposed the three laws of motion.", "answer": "Who is Isaac Newton?"},
    {"points": 500, "category": 3, "question": "This island nation is the largest in the world.", "answer": "What is Greenland?"},
    {"points": 500, "category": 4, "question": "This empire was ruled by Genghis Khan.", "answer": "What is the Mongol Empire?"},
]

# CSS for Jeopardy board
st.markdown("""
<style>
    .stApp {
        background-color: #000033;
    }
    .stButton > button {
        width: 100%;
        height: 120px;
        font-size: 48px;
        font-weight: bold;
        background-color: #0000CC;
        color: white;
        border: 5px solid #000000;
        border-radius: 0px;
        margin: 2px;
    }
    .stButton > button:hover {
        background-color: #000099;
        color: white;
    }
    .big-button button {
        height: 80px !important;
        font-size: 28px !important;
    }
    .category-header {
        background-color: #0000CC;
        color: white;
        padding: 25px;
        text-align: center;
        font-size: 22px;
        font-weight: bold;
        border: 5px solid #000000;
        margin: 2px;
        border-radius: 0px;
        min-height: 80px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    [data-testid="stMetricValue"] {
        font-size: 36px;
        font-weight: bold;
        color: white;
    }
    [data-testid="stMetricLabel"] {
        color: white;
        font-size: 18px;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 100%;
    }
    h1 {
        color: white;
    }
    [data-testid="stNumberInput"] label {
        color: white;
        font-size: 18px;
    }
    [data-testid="stNumberInput"] input {
        font-size: 24px;
        height: 60px;
    }
    [data-testid="stTextInput"] label {
        color: white;
        font-size: 18px;
    }
    [data-testid="stTextInput"] input {
        font-size: 20px;
        height: 50px;
    }
</style>
""", unsafe_allow_html=True)

# Team setup screen
if st.session_state.num_teams is None:
    st.markdown("<h1 style='text-align: center; color: white;'>🎮 JEOPARDY - Team Setup</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: white; padding: 20px;'>How many teams are playing?</h3>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        num = st.number_input("Number of teams (2-8):", min_value=2, max_value=8, value=2)
        st.write("")
        
        if st.session_state.setup_step == 1:
            st.markdown('<div class="big-button">', unsafe_allow_html=True)
            if st.button("Next: Enter Team Names", type="primary", use_container_width=True):
                st.session_state.num_teams = num
                st.session_state.setup_step = 2
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        
        elif st.session_state.setup_step == 2:
            st.markdown("<h3 style='text-align: center; color: white; padding: 20px;'>Enter team names:</h3>", unsafe_allow_html=True)
            team_names = []
            for i in range(st.session_state.num_teams):
                name = st.text_input(f"Team {i+1} name:", value=f"Team {i+1}", key=f"team_name_{i}")
                team_names.append(name)
            
            st.write("")
            st.markdown('<div class="big-button">', unsafe_allow_html=True)
            if st.button("Start Game", type="primary", use_container_width=True):
                st.session_state.team_names = team_names
                st.session_state.team_scores = {name: 0 for name in team_names}
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

# Main game
else:
    # Title and team scores
    st.title("🎮 JEOPARDY")
    
    # Display team scores
    cols = st.columns(st.session_state.num_teams)
    for i, (team, score) in enumerate(st.session_state.team_scores.items()):
        with cols[i]:
            st.metric(team, f"${score}")
    
    st.markdown("---")

    # If no question is selected, show the board
    if st.session_state.current_question is None:
        # Show categories
        cols = st.columns(5)
        for i, cat in enumerate(categories):
            with cols[i]:
                st.markdown(f'<div class="category-header">{cat}</div>', unsafe_allow_html=True)
        
        # Show question board (5 rows x 5 columns)
        for point_value in [100, 200, 300, 400, 500]:
            cols = st.columns(5)
            for cat_idx in range(5):
                with cols[cat_idx]:
                    # Find question for this cell
                    q_idx = None
                    for idx, q in enumerate(questions):
                        if q['points'] == point_value and q['category'] == cat_idx:
                            q_idx = idx
                            break
                    
                    if q_idx is not None and q_idx not in st.session_state.answered:
                        if st.button(f"${point_value}", key=f"btn_{q_idx}"):
                            st.session_state.current_question = q_idx
                            st.session_state.show_answer = False
                            st.rerun()
                    else:
                        st.button("✓", key=f"done_{point_value}_{cat_idx}", disabled=True)

    # If a question is selected, show it full screen
    else:
        q_idx = st.session_state.current_question
        q = questions[q_idx]
        
        st.markdown(f"<h1 style='text-align: center; color: white; font-size: 80px;'>${q['points']}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h2 style='text-align: center; padding: 80px 40px; font-size: 36px; line-height: 1.6; color: white;'>{q['question']}</h2>", unsafe_allow_html=True)
        
        # Show answer button
        if not st.session_state.show_answer:
            if st.button("Show Answer", type="primary", use_container_width=True):
                st.session_state.show_answer = True
                st.rerun()
        
        # If answer is shown, display it and team buttons
        if st.session_state.show_answer:
            st.markdown(f"<h2 style='text-align: center; color: green; padding: 30px; font-size: 32px;'>✅ Answer: {q['answer']}</h2>", unsafe_allow_html=True)
            st.markdown("---")
            st.markdown("<h3 style='text-align: center;'>Which team got it correct?</h3>", unsafe_allow_html=True)
            st.write("")
            
            # Create buttons for each team to award points
            cols = st.columns(st.session_state.num_teams + 1)
            
            for i, team in enumerate(st.session_state.team_scores.keys()):
                with cols[i]:
                    if st.button(f"✅ {team}", key=f"correct_{team}", use_container_width=True):
                        st.session_state.team_scores[team] += q['points']
                        st.session_state.answered.append(q_idx)
                        st.session_state.current_question = None
                        st.session_state.show_answer = False
                        st.rerun()
            
            with cols[st.session_state.num_teams]:
                if st.button("❌ No one", key="no_one", use_container_width=True):
                    st.session_state.answered.append(q_idx)
                    st.session_state.current_question = None
                    st.session_state.show_answer = False
                    st.rerun()
        
        st.markdown("---")
        if st.button("Back to Board"):
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.rerun()

    # Game over
    if len(st.session_state.answered) == 25:
        st.markdown("---")
        st.success("🎉 Game Complete!")
        
        # Show final scores
        for team, score in st.session_state.team_scores.items():
            st.write(f"**{team}: ${score}**")
        
        # Find winner
        winner = max(st.session_state.team_scores, key=st.session_state.team_scores.get)
        st.balloons()
        st.write(f"### 🏆 Winner: {winner}!")
        
        if st.button("Play Again"):
            st.session_state.num_teams = None
            st.session_state.team_names = []
            st.session_state.team_scores = {}
            st.session_state.answered = []
            st.session_state.current_question = None
            st.session_state.show_answer = False
            st.session_state.setup_step = 1
            st.rerun()