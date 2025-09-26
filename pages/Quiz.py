import streamlit as st

# Shark knowledge quiz
st.set_page_config(page_title="Shark Knowledge Quiz", page_icon="🦈")
st.markdown("Test your shark knowledge with this quiz!")
st.sidebar.header("Quiz")

# Image 1
st.image("Images/White_shark.jpg", caption = "What do you know?")
score = 0

# Question One
Q1 = st.radio(     # New
    "1. What is the most ferocious species of shark?",
    ["Great White Shark", "Bull Shark", "Whale Shark", "Sandshark"]
)
if Q1 == "Bull Shark":
    score += 1

# Question Two
Q2 = st.multiselect(    # New
    "2. " "Which of the following sharks are above 20 feet in length?",
    ["Tiger Shark", "Hammerhead Shark", "Basking Shark", "Whale Shark", "Great White Shark"]
    )
if "Basking Shark" in Q2 and "Whale Shark" in Q2 and "Great White Shark" in Q2 and len(Q2) == 3:
    score += 1

# Question Three
Q3 = st.number_input(    # New
    "3. How many teeth does the average shark have in its lifetime?",
    min_value = 0, max_value = 70000, value = 0, step = 1000
)
if 20000 <= Q3 <= 30000:
    score += 1

# Image 2
st.image("Images/tiny shark.jpeg", caption = "This is a Grey Reef Shark!")

# Question Four
Q4 = st.multiselect(
    "4. Which of the following sharks are commonly found off the coast of Austrailia?",
    ["Great White Shark", "Tiger Shark", "Hammerhead Shark", "Nurse Shark"] 
)
if "Great White Shark" in Q4 and "Tiger Shark" in Q4 and len(Q4) == 2:
    score += 1

# Image 3
st.image("Images/BaskingShark.jpg", caption = "Basking Sharks aren't carnivores, they're harmless! They eat zooplankton and cephelopods.")

# Question Five
Q5 = st.slider(     # New
    "5. On average, how many unprovoked shark attacks are recorded globally per year?", 0, 500,
)
if 60 <= Q5 <= 65:
    score += 1

if score == 5:
    st.success("You really know your stuff, WOW! Consider pursuing ichthyology in college!!!")
    st.image("Images/five starts.jpeg", caption = "Absolutely Amazing!! Perfect Score!!")
elif score== 3 or score == 4:
    st.info("Good job! You know a decent amount about sharks.")
    st.image("Images/you did it!.jpeg")
else:
    st.info("You need to study and refresh your memory on shark facts!")
    st.image("Images/frusturated.jpeg")
    
