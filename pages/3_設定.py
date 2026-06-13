import streamlit as st
import sqlite3
import pandas as pd

st.title("⚙️ 設定")

# ==========================
# DB読込
# ==========================

conn = sqlite3.connect("keiba.db")

df = pd.read_sql(
    """
    SELECT *
    FROM bets
    ORDER BY id DESC
    """,
    conn
)

conn.close()

# ==========================
# データ情報
# ==========================

st.header("📁 データ情報")

st.write(f"登録件数 : {len(df)} 件")

if len(df) > 0:

    st.write(
        f"最終登録日 : {df['date'].max()}"
    )

    st.write(
        f"総投資額 : {df['amount'].sum():,}円"
    )

    st.write(
        f"総払戻額 : {df['return_amount'].sum():,}円"
    )

else:

    st.info("データがありません")

st.divider()

# ==========================
# CSV出力
# ==========================

st.header("📤 CSV出力")

csv = df.to_csv(
    index=False,
    encoding="utf-8-sig"
)

st.download_button(
    label="CSVダウンロード",
    data=csv,
    file_name="keiba_bets.csv",
    mime="text/csv"
)

st.divider()

# ==========================
# 個別削除
# ==========================

st.header("🗑 個別削除")

if len(df) == 0:

    st.info("削除対象がありません")

else:

    for _, row in df.iterrows():

        col1, col2 = st.columns([8, 1])

        with col1:

            st.write(
                f"📅 {row['date']} | "
                f"{row['race_place']} {row['race_no']}R | "
                f"{row['bet_type']} | "
                f"{row['selection']} | "
                f"{row['amount']:,}円"
            )

        with col2:

            if st.button(
                "削除",
                key=f"delete_{row['id']}"
            ):

                conn = sqlite3.connect(
                    "keiba.db"
                )

                cursor = conn.cursor()

                cursor.execute(
                    """
                    DELETE FROM bets
                    WHERE id = ?
                    """,
                    (int(row["id"]),)
                )

                conn.commit()
                conn.close()

                st.success(
                    "削除しました"
                )

                st.rerun()

st.divider()

# ==========================
# 全データ削除
# ==========================

st.header("☢️ 全データ削除")

st.warning(
    "この操作は元に戻せません"
)

confirm = st.checkbox(
    "全データ削除を有効にする"
)

if confirm:

    if st.button(
        "全データ削除"
    ):

        conn = sqlite3.connect(
            "keiba.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM bets"
        )

        conn.commit()
        conn.close()

        st.success(
            "全データを削除しました"
        )

        st.rerun()

st.divider()

# ==========================
# システム情報
# ==========================

st.header("ℹ️ システム情報")

st.write("Version : 1.0.0")

st.write("Database : keiba.db")

st.write(
    f"登録件数 : {len(df)}"
)