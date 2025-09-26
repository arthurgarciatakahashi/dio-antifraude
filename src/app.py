import streamlit as st
from services.blob_service import upload_blob
from services.credit_card_service import analize_credit_card
def configure_interface():
    st.title("upload de arquivos - arthur - dio azure fake docs")
    upload_file = st.file_uploader("Escolha o arquivo", type("png", "jpg", "jpeg"))

    if upload_file is not None:
        fileName = upload_file.name
        blob_url = upload_blob(upload_file, fileName)
        if blob_url is not None:
            st.write("Arquivo {fileName} enviado com sucesso ao Azure Blob Storage")
            credit_card_info = analize_credit_card(blob_url)
            show_image_and_validation(blob_url, credit_card_info)
        else:
            st.write("erro ao enviar arquivo {fileName}")

    if __name__ == "__main__":
        configure_interface()

def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="imagem enviada", use_column_width=True)
    st.write("resultado da validação")
    if credit_card_info and credit_card_info["card_name"]:
        st.markdown(f"<h1 style='color: green;'>Cartão Válido</h1>", unsafe_allow_html=True)
        st.write("Nome do titular: {credit_card_info['card_name']}")
    else:
        st.markdown(f"<h1 style='color: red;'>Cartão Inválido</h1>", unsafe_allow_html=True)
        st.write("este não é um cartão válido")
