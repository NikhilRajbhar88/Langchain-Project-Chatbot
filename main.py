import streamlit as st
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load .env file

# ---------------------------
# Setup OpenRouter API Keys
# ---------------------------
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"


# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="DeepSeek AI Chatbot", page_icon="🤖")
st.title("🤖 Simple AI Q&A Chatbot")

st.write("Ask any question and I will give respond")

user_input = st.text_input("Enter your question:")

# ---------------------------
# LangChain Prompt Template
# ---------------------------
template = """
You are a helpful AI assistant. Answer the user question clearly.

### Question:
{question}

### Answer:
"""

prompt = PromptTemplate(
    input_variables=["question"],
    template=template
)

# ---------------------------
# Load Model (DeepSeek via OpenRouter)
# ---------------------------
llm = ChatOpenAI(
    model="deepseek/deepseek-chat",   # MODEL NAME FROM OPENROUTER
    temperature=0.5
)

# ---------------------------
# Generate Output
# ---------------------------
if st.button("Get Answer"):
    if user_input.strip() == "":
        st.warning("Please enter a question!")
    else:
        formatted_prompt = prompt.format(question=user_input)
        response = llm.invoke(formatted_prompt)
        st.success(response.content)