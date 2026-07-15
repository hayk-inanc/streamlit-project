import streamlit as st
import pandas as pd

st.header("HELLO!")

def get_df():

    file = st.file_uploader("Загрузите файл", type=['csv'])

    if "df" not in st.session_state:

        if file is None:
            st.warning("Для начала работы загрузите файл")
            st.stop()

        df = pd.read_csv(file)
        st.session_state["df"] = df
    else:
        df = st.session_state["df"]
    return df

df = get_df()

# добавить selectbox с выбором категории и сохранять выбор в session state 


def selectbox_by_category(df):
    values = ["all", *df.category.unique()]

    selected_category = st.selectbox(
        "Укажите категорию: ", 
        values,
        index= values.index(st.session_state["selected_category"]) 
            if 'selected_category' in st.session_state 
            else 0
    )

    st.session_state["selected_category"] = selected_category
    return selected_category

selected_category = selectbox_by_category(df)
st.dataframe(df if selected_category == 'all' else df[df.category == selected_category])

