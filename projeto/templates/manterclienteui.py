
import streamlit as st
import pandas as pd
import time
from service import Service

class ManterClienteUI:

    def main():
        st.header("Cadastro de Clientes")

       
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"]) #cria quatro abas para organizar as operações do cadastro e cada aba chama seu respectivo metodo

        with tab1:
            ManterClienteUI.listar()

        with tab2:
            ManterClienteUI.inserir()

        with tab3:
            ManterClienteUI.atualizar()

        with tab4:
            ManterClienteUI.excluir()

    def listar():
        
        clientes = Service.cliente_listar()#vai buscar os clientes através da classe Service

        
        if len(clientes) == 0:#verifica se existe algum cliente cadastrado
            st.write("Nenhum cliente cadastrado")
        else:
            #cria uma lista vazia para armazenar os dados dos clientes
            list_dic = []

            
            for obj in clientes:#percorre todos os clientes encontrados
               
                list_dic.append(obj.to_dict()) #transforma cada objeto Cliente em um dicionário O to_dict() retorna os dados sem a senha

         
            df = pd.DataFrame(list_dic)   #transforma a lista de dicionários em um DataFrame

           
            st.dataframe(df) # exibe os dados dos clientes em formato de tabela


    def inserir():

        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        foto = st.file_uploader("Escolha sua foto de perfil",type=["png", "jpg", "jpeg"],key="foto_cadastro")#permite o usuario selecionar sua foto de perfil
        imagem = foto.getvalue() if foto else None  #transforma essa fot em bytes para ser armazenada

        if st.button("Inserir"):
            try:
                
                Service.cliente_inserir(nome, email, fone, senha, imagem)#envia os dados para o método de cadastro da Service

                st.success("Cliente inserido com sucesso")

                time.sleep(2)

                st.rerun()

            except Exception as erro:

                st.error(str(erro))


    def atualizar():

        
        clientes = Service.cliente_listar()#busca todos os clientes cadastrados


        if len(clientes) == 0: # verifica se existe algum cliente
            st.write("Nenhum cliente cadastrado")
        else:
           
            op = st.selectbox("Atualização de Clientes", clientes) # O usuário escolhe qual cliente deseja atualizar

           
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Nova senha",op.get_senha(),type="password")
            foto = st.file_uploader("Escolha sua foto de perfil",type=["png", "jpg", "jpeg"], key="foto_atualizar_cliente")
            imagem = foto.getvalue() if foto else None

            if st.button("Atualizar"):
                try:
                    id = op.get_id()
                    Service.cliente_atualizar(id, nome, email, fone, senha, imagem)
                    st.success("Cliente atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()

                except Exception as erro:
                    st.error(str(erro))

    def excluir():

        clientes = Service.cliente_listar()#busca todos os clientes cadastrados
        
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado")#verifica se existe algum cliente
        else:
            op = st.selectbox("Exclusão de Clientes", clientes) # Cria uma caixa de seleção para escolher o cliente