import streamlit as st
import matplotlib.pyplot as plt 
import seaborn as sns

st.header("HELLO!")

if 'df' not in st.session_state:
    st.warning("Перед просмотром dashboard загрузите данные")
    st.stop()

df = st.session_state["df"]

def draw_bar(df):
    fig, ax = plt.subplots()

    sns.barplot(
        data=df, 
        x="customer_gender",
        y="revenue",
        estimator=sum,
        ax=ax
    )

    st.pyplot(fig)


draw_bar(df)

# сделать проверку наличия df в session_state 
# если его нет, вывести warning
# если он есть, вывести barplot суммарный revenue по gender