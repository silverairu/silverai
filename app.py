import streamlit as st
from duckduckgo_search import DDGS
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(page_title="SilverAI", page_icon="🤖")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "messages" not in st.session_state:
    st.session_state.messages = []

def search_internet(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=1))
            if not results:
                return "Ничего не найдено."
            text = str(results[0].get('body', ''))
            text = ' '.join(text.split())
            if '.' in text:
                text = text[:text.index('.')+1]
            if len(text) > 100:
                text = text[:100] + "..."
            return text
    except:
        return "Ошибка поиска."

if not st.session_state.logged_in:
    st.title("🔒 SilverAI")
    st.write("Введите пароль для доступа")
    password = st.text_input("Пароль:", type="password")
    if st.button("Войти"):
        if password == "0980982015098":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ Неверный пароль!")
    st.stop()

st.title("🤖 SilverAI")
st.write("Задайте вопрос, и я найду ответ в интернете")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Напишите ваш вопрос..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Ищу в интернете..."):
            answer = search_internet(prompt)
            st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
    if st.button("✏️ Исправить ответ"):
        st.session_state.edit_mode = True

if st.session_state.get("edit_mode"):
    st.write("### Исправьте последний ответ:")
    last_answer = st.session_state.messages[-1]["content"]
    new_answer = st.text_area("", value=last_answer, height=100)
    if st.button("💾 Сохранить исправление"):
        st.session_state.messages[-1]["content"] = new_answer
        st.session_state.edit_mode = False
        st.success("✅ Ответ обновлен!")
        st.rerun()

if st.button("🚪 Выйти"):
    st.session_state.logged_in = False
    st.session_state.messages = []
    st.rerun()
