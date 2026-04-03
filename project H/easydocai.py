import streamlit as st
import time

# Настройка страницы
st.set_page_config(page_title="EasyDoc AI", page_icon="🤖")

st.title("🤖 EasyDoc AI")
st.subheader("Ваш личный ИИ-юрист для бизнеса")

# Выбор языка
lang = st.radio("Выберите язык / Тілді таңдаңыз:", ("Русский", "Қазақша"))

if lang == "Русский":
    doc_type = st.text_input("Какой документ вам нужно составить?", placeholder="Например: Трудовой договор")

    if doc_type:
        st.write(f"📝 Отлично! Давайте заполним данные для документа: **{doc_type}**")
        name = st.text_input("ФИО сотрудника или клиента:")
        salary = st.text_input("Сумма или заработная плата:")

        if st.button("Сгенерировать документ"):
            with st.spinner("ИИ анализирует данные и составляет документ..."):
                time.sleep(2)

            st.success("🎉 Документ готов!")

            # Кнопка скачивания (имитация)
            st.download_button(label="📄 Скачать готовый PDF", data="Документ", file_name=f"{doc_type}.pdf")

            # Объяснение
            st.info(f"**Суть документа простыми словами:** Вы заключаете соглашение с {name} на сумму {salary}.")

            # Пошаговый гайд
            st.markdown("""
            **Что делать дальше:**
            1. Распечатайте документ в 2-х экземплярах.
            2. Подпишите на последней странице.
            """)
else:
    # Казахская версия
    doc_type = st.text_input("Қандай құжат жасау керек?", placeholder="Мысалы: Еңбек шарты")

    if doc_type:
        st.write(f"📝 Түсінікті. Құжатты толтыру үшін мәліметтерді енгізіңіз: **{doc_type}**")
        name = st.text_input("Аты-жөні:")
        salary = st.text_input("Келісілген сома/жалақы:")

        if st.button("Құжатты дайындау"):
            with st.spinner("Жасанды интеллект құжатты дайындап жатыр..."):
                time.sleep(2)

            st.success("🎉 Құжат дайын!")

            st.download_button(label="📄 Дайын PDF-ті жүктеп алу", data="Құжат", file_name=f"{doc_type}.pdf")

            st.info(f"**Қысқаша түсініктеме:** Сіз {name} мырзамен/ханыммен келісімшарт жасайсыз. Сомасы: {salary}.")

            st.markdown("""
            **Келесі қадамдар:**
            1. Құжатты 2 данада басып шығарыңыз.
            2. Соңғы бетке қол қойыңыз.
            """)
