import streamlit as st

st.set_page_config(page_title="Atendimento Advocacia EFG", page_icon="😂")
st.title("Atendimento Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

faq = {
    "Qual é o horário de atendimento?": "Nosso horário de atendimento é de segunda a sexta, das 09:00 às 18:00.",
    "Como agendar uma consulta?": "Para agendar uma consulta, preencha o formulário em nosso site ou entre em contato pelo telefone ou WhatsApp.",
    "Quais áreas do Direito vocês atendem?": "Atuamos nas áreas de Direito Civil, Trabalhista, Família, Previdenciário, Empresarial e Criminal.",
    "Qual é o valor da consulta?": "O valor da consulta pode variar de acordo com o tipo de atendimento. Entre em contato para mais informações.",
    "Onde fica localizado o escritório?": "Estamos localizados na Rua Exemplo Jurídico, nº 456, Centro.",
    "Falar com um advogado": "Você pode falar diretamente com um advogado pelo WhatsApp clicando no botão abaixo.",
}

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

pergunta = st.chat_input("Digite sua pergunta ou escolha uma das sugetões em cima:")

for key in faq.keys():
    if st.button(key):
        pergunta = key

if pergunta:
    resposta = faq.get(pergunta, "Desculpe, não temos resposta para isso.")

    st.session_state.messages.append({"role": "user", "content": pergunta})
    st.session_state.messages.append({"role": "assistant", "content": resposta})

    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        st.markdown(resposta)

    if pergunta == "Falar com o secretário":
        zap_url = "https://wa.me/5561982885767"
        st.markdown(f"[Clique aqui para falar no WhatsApp]({zap_url})")