import streamlit as st
from pymongo import MongoClient
import pandas as pd

# conexão mongodb
client = MongoClient("mongodb://mongodb:27017/")

db = client["eshop"]
colecao = db["clientes"]

st.title("E-Shop Brasil")

menu = st.sidebar.selectbox(
    "Menu",
    ["Inserir", "Consultar", "Editar", "Excluir"]
)

# INSERIR
if menu == "Inserir":

    nome = st.text_input("Nome")
    email = st.text_input("Email")

    if st.button("Salvar"):

        colecao.insert_one({
            "nome": nome,
            "email": email
        })

        st.success("Cliente cadastrado!")

# CONSULTAR
elif menu == "Consultar":

    dados = list(colecao.find())

    if dados:

        df = pd.DataFrame(dados)

        st.dataframe(df)

# EDITAR
elif menu == "Editar":

    email = st.text_input("Email do cliente")
    novo_nome = st.text_input("Novo nome")

    if st.button("Atualizar"):

        colecao.update_one(
            {"email": email},
            {"$set": {"nome": novo_nome}}
        )

        st.success("Atualizado!")

# EXCLUIR
elif menu == "Excluir":

    email = st.text_input("Email")

    if st.button("Excluir"):

        colecao.delete_one({
            "email": email
        })

        st.success("Cliente removido!")