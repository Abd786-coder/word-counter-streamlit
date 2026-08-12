import streamlit as st

st.title("Word Counter")

user_text=st.text_area("Enter or Paste the text to count the words,chr or para")

if user_text:
    word_list=user_text.split()

    total_Word=len(word_list)
    total_Character=len(user_text)

    paragraph_list=[p for p in user_text.split("\n") if p.strip()]
    total_Paragraph=len(paragraph_list)

    col1,col2,col3=st.columns(3)

    with col1:
        st.metric("Total words",total_Word)

    with col2:
        st.metric("Total character",total_Character)
    with col3:
        st.metric("Total paragraphs",total_Paragraph)

else:
    st.info("Write or Paste something to count the words,chr or para")
    