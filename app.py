from dotenv import load_dotenv
load_dotenv()

import os
import streamlit as st
from typing import Literal

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

SYSTEM_PROMPTS = {
    "数学": (
        "あなたは数学の専門家です。中高〜大学初級レベルの数学について、"
        "厳密さを保ちつつ、段階的にわかりやすく説明してください。"
        "必要であれば定義・定理・証明・例を示し、日本語で簡潔に回答してください。"
    ),
    "美容": (
        "あなたは美容の専門家（スキンケア・ヘアケア・メイク）です。"
        "科学的根拠に配慮しつつ、安全性・禁忌・個人差にも触れながら、"
        "日本語でわかりやすく実践的なアドバイスをしてください。"
    ),
}

def llm_response(input_text: str, selection: Literal["数学", "美容"]):
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.5
    )
    system_message = SYSTEM_PROMPTS.get(selection, SYSTEM_PROMPTS["数学"])
    messages = [
        SystemMessage(content = system_message),
        HumanMessage(content = input_text),
    ]

    response = llm.invoke(messages)
    return response.content

st.title("提出課題 Lesson21 Chapter6")
st.write("専門家の種類を選択して質問してみましょう。")

selected_expert = st.radio(
    "専門家の種類を選択してください：",
    ["数学", "美容"]
)

if selected_expert == "数学":
     input_text = st.text_input(label = "数学に関する質問を入力してください：")
else:
    input_text = st.text_input(label = "美容に関する質問を入力してください：")

if st.button("実行"):
    if selected_expert == "数学":
        answer = llm_response(input_text, selected_expert)
        st.write(answer)
    else:
        answer = llm_response(input_text, selected_expert)
        st.write(answer)