from gtts import gTTS
import os
import streamlit as st
import pandas as pd
import google.generativeai as genai

genai.configure(api_key="GOOGLE_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(page_title="Smart Library Assistant")

st.title("📚 Smart Library Assistant")

# Load dataset
df = pd.read_csv("data.csv")

st.subheader("Books Dataset")
st.dataframe(df.head())

# Search section
st.header("🔍 Search Book")

book_name = st.text_input("Enter Book Title")

if book_name:
    result = df[df["title"].str.contains(book_name, case=False, na=False)]

    if not result.empty:
        st.success("Book Found!")

        st.write("### Book Details")

        st.write("**Title:**", result.iloc[0]["title"])
        st.write("**Author:**", result.iloc[0]["authors"])
        st.write("**Category:**", result.iloc[0]["categories"])
        st.write("**Published Year:**", result.iloc[0]["published_year"])
        st.write("**Description:**")
        st.header("🤖 Ask AI About This Book")

        question = st.text_input("Ask a question about this book")

        if st.button("Ask AI"):
            prompt = f"""
            Book Title: {result.iloc[0]['title']}
            Author: {result.iloc[0]['authors']}
            Category: {result.iloc[0]['categories']}
            Description:
            {result.iloc[0]['description']}

            User Question:
            {question}

            Answer in a simple and helpful way.
            """

            response = model.generate_content(prompt)
            st.success(response.text)
        
        if st.button("🔊 Read Description"):
           text = result.iloc[0]["description"]

           tts = gTTS(text=text, lang="en")
           tts.save("description.mp3")

           audio_file = open("description.mp3", "rb")
           st.audio(audio_file.read())
        thumbnail = result.iloc[0]["thumbnail"]

        if pd.notna(thumbnail):
            st.image(thumbnail, width=200)
    else:
        st.error("Book Not Found")