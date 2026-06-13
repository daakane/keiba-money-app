import streamlit as st
import sqlite3
import pandas as pd

st.title("💰 結果入力")

# ==========================
# 未精算馬券取得
# ==========================

conn = sqlite3.connect("keiba.db")

df = pd.read_sql(
    """
    SELECT *
    FROM bets
    WHERE return_amount = 0
    ORDER BY date DESC
    """,
    conn
)

conn.close()

if len(df) == 0:

    st.success(
        "未精算馬券はありません"
    )

    st.stop()

# ==========================
# 一覧表示
# ==========================

for _, row in df.iterrows():

    st.divider()

    st.write(
        f"📅 {row['date']}"
    )

    st.write(
        f"🏇 {row['race_place']} {row['race_no']}R"
    )

    st.write(
        f"🎫 {row['bet_type']} {row['selection']}"
    )

    st.write(
        f"購入額: {row['amount']:,}円"
    )

    payout = st.number_input(
        "払戻金",
        min_value=0,
        step=100,
        key=f"return_{row['id']}"
    )

    if st.button(
        "登録",
        key=f"save_{row['id']}"
    ):

        conn = sqlite3.connect(
            "keiba.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE bets
            SET return_amount = ?
            WHERE id = ?
            """,
            (
                int(payout),
                int(row["id"])
            )
        )

        conn.commit()
        conn.close()

        st.success(
            "払戻金を登録しました"
        )

        st.rerun()