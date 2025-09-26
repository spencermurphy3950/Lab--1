import streamlit as st

# Configure the page
st.set_page_config(
    page_title="Web Dev Lab01 Home",
    page_icon = "🏡"
)

# Title of App
st.title("Web Development Lab01")

# Assignment Data 
# TODO: Fill out your team number, section, and team members

st.header("CS 1301")
st.subheader("Web Development - Section D")
st.subheader("Spencer Murphy")


# Introduction
# TODO: Write a quick description for all of your pages in this lab below, in the form:
#       1. **Home Page**: Welcome to the home page. Links can be accessed on the left.
#       2. **Portfolio**: This page is all about me, my activities, experience and intrests. 
#       3. **Quiz**: This page is a quiz made about sharks. It will test your knowledge of sharks based on five specific questions!

st.write("""
Welcome to our Streamlit Web Development Lab01 app! You can navigate between the pages using the sidebar to the left. The following pages are:

1. Home Page: Welcome to the home page. Links can be accessed on the left.
2. Portfolio - This page is all about me, my activities, experience and intrests. 
3. Quiz - This page is a quiz made about sharks. It will test your knowledge of sharks based on five specific questions!

""")

