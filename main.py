import streamlit as st
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# ---------------------------
# API KEY HANDLING
# ---------------------------

# 1. Read from Streamlit Cloud secrets if available
api_key = st.secrets.get("OPENROUTER_API_KEY", None)

# 2. Otherwise use your local hard-coded key (LOCAL ONLY)
if api_key is None:
    api_key = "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"   # <--- put your real key here

# 3. Configure OpenRouter as OpenAI-compatible API
os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"


# ---------------------------
# Streamlit UI
# ---------------------------

st.set_page_config(page_title="DeepSeek AI Chatbot", page_icon="🤖")
st.title("🤖 Simple AI Q&A Chatbot")

st.write("Ask any question and I will respond.")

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
    model="deepseek/deepseek-chat",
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
