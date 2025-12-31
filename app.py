from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st

#Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a professional translator. Translate from English to French. Only output the translation"),
        ("user","Text: {text}")
    ]
)

#streamlit framework

st.title("Translate from English to French")
input_text = st.text_input("Enter text to translate!")

#ollama : mistral llm
llm = Ollama(model="mistral")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"text" : input_text}))