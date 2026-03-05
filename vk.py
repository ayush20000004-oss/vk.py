import streamlit as st
import pandas as pd
import os
import time

# -------------------------------
# Fixed Credentials
# -------------------------------

FIXED_USERNAME = "SraAyu"
FIXED_PASSWORD = "24022908"
DATA_FILE = "grievances.csv"

# -------------------------------
# Session State Initialization
# -------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_slide" not in st.session_state:
    st.session_state.current_slide = "Login"

if "history_access" not in st.session_state:
    st.session_state.history_access = False

if "conversation" not in st.session_state:
    st.session_state.conversation = {}

# -------------------------------
# Pink Background + Green Text
# -------------------------------

st.markdown("""
<style>

.stApp{
background-color:#FFB6C1;
}

h1,h2,h3,h4,h5,h6,p,label,div{
color:#006400;
font-weight:bold;
}

.stButton>button{
background-color:#FF1493;
color:#006400;
font-weight:bold;
border-radius:10px;
height:40px;
width:200px;
}

textarea,input{
background-color:#FFE4E1 !important;
color:#006400 !important;
}

</style>
""",unsafe_allow_html=True)

# -------------------------------
# Slide Navigation
# -------------------------------

def go_to_slide(name):
    st.session_state.current_slide = name


# -------------------------------
# Slide 1 : LOGIN
# -------------------------------

if st.session_state.current_slide == "Login":

    st.title("💗 SraAyu's Secret Desire Portal 💗")
    st.subheader("Enter your secret credentials")

    username = st.text_input("Username")
    password = st.text_input("Password",type="password")

    if st.button("Login"):

        if username == FIXED_USERNAME and password == FIXED_PASSWORD:

            st.session_state.logged_in = True
            st.success("Welcome SraAyu 💖")

            go_to_slide("Welcome")

            st.rerun()

        else:
            st.error("Incorrect username or password")


# -------------------------------
# Slide 2 : VIRAT KOHLI WELCOME
# -------------------------------

elif st.session_state.current_slide == "Welcome":

    st.image(
        "https://img1.hscicdn.com/image/upload/f_auto,t_ds_w_1200,q_60/lsci/db/PICTURES/CMS/381000/381078.jpg",
        use_container_width=True
    )

    st.markdown(
        """
        <div style="
        position:absolute;
        top:40%;
        left:50%;
        transform:translate(-50%,-50%);
        font-size:60px;
        color:white;
        border:6px solid blue;
        padding:30px;
        background-color:rgba(0,0,0,0.5);
        font-weight:bold;
        text-align:center;
        ">
        WELCOME TO WANAPARTHY SECRETS
        </div>
        """,
        unsafe_allow_html=True
    )

    time.sleep(5)

    go_to_slide("Grievance")

    st.rerun()


# -------------------------------
# Slide 3 : GRIEVANCE FORM
# -------------------------------

elif st.session_state.current_slide == "Grievance":

    if not st.session_state.logged_in:
        st.warning("Login required")
        st.stop()

    st.title("💌 Whisper Your Secret")

    grievance_title = st.text_input("Title")

    grievance_text = st.text_area("Tell me what happened")

    mood = st.selectbox(
        "Mood",
        ["Angry","Sad","Neutral","Happy","Naughty"]
    )

    severity = st.slider("Intensity",1,10,5)

    if st.button("Submit"):

        if grievance_title == "" or grievance_text == "":
            st.error("Please fill all required fields")

        else:

            st.session_state.conversation = {
                "Title":grievance_title,
                "Text":grievance_text,
                "Mood":mood,
                "Severity":severity
            }

            go_to_slide("Blocked")

            st.rerun()


# -------------------------------
# Slide 4 : WHY YOU BLOCKED ME
# -------------------------------

elif st.session_state.current_slide == "Blocked":

    st.title("💔 Why did you block me?")

    st.write("You may leave your reply here (optional)")

    her_reply = st.text_area("Her Reply (optional)")

    if st.button("Next"):

        grievance = st.session_state.conversation

        new_row = pd.DataFrame([{
            "Title":grievance["Title"],
            "Text":grievance["Text"],
            "Mood":grievance["Mood"],
            "Severity":grievance["Severity"],
            "Her_Reply":her_reply
        }])

        if os.path.exists(DATA_FILE):

            old = pd.read_csv(DATA_FILE)

            updated = pd.concat([old,new_row],ignore_index=True)

        else:
            updated = new_row

        updated.to_csv(DATA_FILE,index=False)

        go_to_slide("Confirmation")

        st.rerun()


# -------------------------------
# Slide 5 : CONFIRMATION
# -------------------------------

elif st.session_state.current_slide == "Confirmation":

    st.title("💖 Thank You My Beloved")

    st.write("Your intimate conversation has been safely delivered to Ayush 💌, my dear SraAyu.")

    st.write("He will read every word carefully.")

    if st.button("View History"):

        go_to_slide("History")

        st.rerun()


# -------------------------------
# Slide 6 : HISTORY
# -------------------------------

elif st.session_state.current_slide == "History":

    st.title("📖 Conversation History")

    if not st.session_state.history_access:

        pwd = st.text_input("Enter password to view history",type="password")

        if st.button("Unlock"):

            if pwd == FIXED_PASSWORD:

                st.session_state.history_access = True

                st.success("Access granted")

                st.rerun()

            else:
                st.error("Wrong password")

    else:

        if os.path.exists(DATA_FILE):

            data = pd.read_csv(DATA_FILE)

            st.dataframe(data,use_container_width=True)

        else:
            st.info("No conversations yet")

    if st.button("About Portal"):

        go_to_slide("About")

        st.rerun()


# -------------------------------
# Slide 7 : ABOUT
# -------------------------------

elif st.session_state.current_slide == "About":

    st.title("About This Portal")

    st.write("This playful grievance portal was created specially for SraAyu 💗")

    st.write("It allows submitting messages, optional replies, and storing conversation history.")