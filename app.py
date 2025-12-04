from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
load_dotenv()


def ask_llm(role: str, text: str) -> str:
    if role == "A: キャリア相談":
        system_prompt = "あなたはキャリア相談の専門家です。日本語で具体的なアドバイスを3つ教えてください。"
    elif role == "B: 子育て相談":
        system_prompt = "あなたは子育て相談の専門家です。日本語で具体的なアドバイスを3つ教えてください。"
    else:
        system_prompt = "あなたは親切なアシスタントです。日本語でわかりやすく回答してください。"

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=text),
    ]
    return llm.invoke(messages).content

def main():
    st.title("LLM相談アプリ")

    st.write("ラジオボタンで専門家を選び、下の入力欄に相談内容を入力して『送信』を押してください。")

    role = st.radio("専門家の種類", ("A: キャリア相談", "B: 子育て相談"))
    user_text = st.text_area("相談内容", height=150)

    if st.button("送信"):
        if not user_text.strip():
            st.warning("相談内容を入力してください。")
        else:
            with st.spinner("回答を生成中..."):
                answer = ask_llm(role, user_text)
            st.subheader("回答")
            st.write(answer)

if __name__ == "__main__":
    main()
