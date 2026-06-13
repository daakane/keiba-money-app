import streamlit as st
import sqlite3

st.title("📄 馬券登録")

# ==========================
# 前回競馬場記憶
# ==========================

places = [
    "東京",
    "中山",
    "阪神",
    "京都",
    "札幌",
    "函館",
    "福島",
    "新潟",
    "中京",
    "小倉"
]

if "last_place" not in st.session_state:
    st.session_state.last_place = "東京"

# ==========================
# 入力フォーム
# ==========================

with st.form("bet_form"):

    date = st.date_input(
        "日付"
    )

    race_place = st.selectbox(
        "競馬場",
        places,
        index=places.index(
            st.session_state.last_place
        )
    )

    race_no = st.selectbox(
        "レース番号",
        list(range(1, 13))
    )

    with st.expander(
        "レース詳細（任意）",
        expanded=False
    ):

        race_name = st.text_input(
            "レース名"
        )

        distance = st.number_input(
            "距離",
            min_value=1000,
            step=100,
            value=1600
        )

        surface = st.radio(
            "馬場",
            [
                "芝",
                "ダート",
                "障害"
            ],
            horizontal=True
        )

        race_class = st.selectbox(
            "クラス",
            [
                "G1",
                "G2",
                "G3",
                "L",
                "OP",
                "3勝",
                "2勝",
                "1勝",
                "未勝利",
                "新馬"
            ]
        )

    st.divider()

    bet_type = st.radio(
        "券種",
        [
            "単勝",
            "複勝",
            "ワイド",
            "馬連",
            "馬単",
            "三連複",
            "三連単"
        ],
        horizontal=True
    )

    selection = st.text_input(
        "買い目"
    )

    amount = st.selectbox(
        "購入金額",
        [
            100,
            200,
            300,
            500,
            1000,
            2000,
            3000,
            5000,
            10000
        ],
        index=0
    )

    return_amount = st.number_input(
        "払戻金（後で入力可）",
        min_value=0,
        value=0,
        step=100
    )

    submit = st.form_submit_button(
        "登録"
    )

# ==========================
# 登録処理
# ==========================

if submit:

    conn = sqlite3.connect("keiba.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO bets
        (
            date,
            race_place,
            race_no,
            race_name,
            distance,
            surface,
            race_class,
            bet_type,
            selection,
            amount,
            return_amount
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            str(date),
            race_place,
            race_no,
            race_name,
            distance,
            surface,
            race_class,
            bet_type,
            selection,
            int(amount),
            int(return_amount)
        )
    )

    conn.commit()
    conn.close()

    st.session_state.last_place = race_place

    st.success("登録しました")