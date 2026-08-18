# Import Streamlit
import streamlit as st

# Display the application title
st.title("Word Counter")

# Create a text area for entering or pasting text
user_text = st.text_area("Enter or Paste the text to count the words,chr or para")

# Create a submit button
submit = st.button("Submit")

# Check if the submit button has been pressed and text has been entered
if submit and user_text:
    # Split the text into a list of words
    word_list = user_text.split()

    # Count the total number of words
    total_Word = len(word_list)

    # Count the total number of characters
    total_Character = len(user_text)

    # Create a list of non-empty paragraphs
    paragraph_list = [p for p in user_text.split("\n") if p.strip()]

    # Count the total number of paragraphs
    total_Paragraph = len(paragraph_list)

    # Create three columns for the results
    col1, col2, col3 = st.columns(3)

    # Display total words
    with col1:
        st.metric("Total words", total_Word)

    # Display total characters
    with col2:
        st.metric("Total character", total_Character)

    # Display total paragraphs
    with col3:
        st.metric("Total paragraphs", total_Paragraph)

# Show a message when submit is pressed with no text
elif submit and not user_text:
    st.warning("Please write or paste something before pressing Submit")

# Show a message when no text has been entered yet
else:
    st.info("Write or Paste something, then press Submit to count the words,chr or para")
