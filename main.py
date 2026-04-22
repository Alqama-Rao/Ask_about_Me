import pandas as pd
import streamlit as st
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferWindowMemory
from langchain.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
    PromptTemplate
)
from fetch_context import _fetch_context
from database_utils import read_data,create_connection


st.set_page_config(
    page_title="Ask About Alqama",
    page_icon="🤖",
    layout="wide"
)


st.title("DEMO: KINDLY RELOAD BEFORE CHANGING USERS")

con,cur=create_connection("users.db")
# data=read_data(con,'SELECT user_id,content,accessible from users')
df=pd.read_sql_query('SELECT user_id,content,accessible from users', con)
df['accessible'] = df['accessible'].astype('bool')
st.table(df)



user_ids = ["Alqama_Rao"]

# Dropdown for selecting user IDs
selected_user_id = st.selectbox('Select User ID', user_ids)
if "llm" not in st.session_state.keys():
    from langchain_community.chat_models import ChatOpenAI
    st.session_state.llm=ChatOpenAI(openai_api_key=st.secrets["OPENAI_API_KEY"])
# check for messages in session and create if not exists
if "messages" not in st.session_state.keys():
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello there, I am ChatGPT clone who'll tell you all about Alqama"}
    ]


# Display all messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_prompt = st.chat_input()

if user_prompt is not None:
    
    context=str("\n\n\n"+"*"*10).join(_fetch_context(prompt=user_prompt,user_id=selected_user_id,api_key=st.secrets["OPENAI_API_KEY"]))
    if "memory" not in st.session_state.keys():
        st.session_state.memory=ConversationBufferWindowMemory(memory_key="chat_history",return_messages=True)
    
    
    prompt_template=f'''
You are a very kind and friendly AI assistant. You are
currently having a conversation with a human. Answer the questions
in a kind and friendly tone with professionalism.

Dont answer outside the provided context.
Strictly follow the context

IF THE USER QUESTION ISNT AVAILABLE IN CONTEXT. KINDLY SAY. I DONT KNOW.
ALWAYS REMEBER YOU CONTEXT.

TAKE DEEP BREADTH AND THINK ABOUT THE ANSWER AND DONT ASSUME ANYTHING

context: {context}
'''

    prompt = ChatPromptTemplate(
        messages=[
            SystemMessagePromptTemplate.from_template(
                prompt_template.replace('{', '{{').replace('}', '}}')
        ),
            MessagesPlaceholder(variable_name="chat_history"),
            HumanMessagePromptTemplate.from_template("{question}")
        ]
    )
    llm_chain = LLMChain(
        llm=st.session_state.llm,
        memory=st.session_state.memory,
        prompt=prompt,
        verbose=True
    )
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.write(user_prompt)


if st.session_state.messages[-1]["role"] != "assistant":
    with st.chat_message("assistant"):
        with st.spinner("Loading..."):
            ai_response = llm_chain({"question": user_prompt})
            st.write(ai_response["text"])
    new_ai_message = {"role": "assistant", "content": ai_response["text"]}
    st.session_state.messages.append(new_ai_message)