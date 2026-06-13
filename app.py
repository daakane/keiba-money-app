import streamlit as st
from modules.db import create_table

create_table()

st.set_page_config(
    page_title="競馬収支管理",
    page_icon="🏇",
    layout="wide"
)

st.title("🏇競馬収支管理")

st.markdown("""
### メニュー

左上のサイドバーから選択してください

📄 入力  
📊 分析  
⚙️ 設定
""")

st.info(
    "まずは『入力』から馬券を登録してください。"
)