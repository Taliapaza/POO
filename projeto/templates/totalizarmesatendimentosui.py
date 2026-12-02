#imports 
import streamlit as st
import pandas as pd
from service import Service
from datetime import date

class TotalizarMeusAtendimentosUI:
    def main():
        st.header("Totalizar Meus Atendimentos")

        #Informar o intervalo de tempo: 
        data_inicio = st.date_input("Data inicial", date.today()) #inicio
        data_fim = st.date_input("Data final", date.today()) #fim

        if st.button("Consultar"): #quando pressionar o botão:

            if data_inicio > data_fim: #se a data do inicio for maior do que o fim (não dá)
                st.error("Informe um período válido.") 

            else:
                resultado = Service.atendimento_totalizar_meus_atendimentos( #procurar os atendimentos do profissional logado
                    st.session_state["usuario_id"], #id do usuario
                    data_inicio, #inicio 
                    data_fim #fim 
                )

                #ver se existe atendimento no período 
                if len(resultado) == 0: 
                    #se não tiver nenhuma na lista quer dizer que não tem nenhum no período pq essa lista foi feita depois de filtrar os atendimentos do período 
                    st.write("Nenhum atendimento encontrado nesse período.")

                else: #se tiver atendimentos no período 
                    df = pd.DataFrame(resultado) #transformar em uma tabela 

                    st.subheader("Quantidade de Serviços Realizados") #subheader é subtítulo 
                    st.dataframe(df, hide_index=True) #comando pra ocultar o id da tabela 

                    # Apresenta um gráfico com a quantidade de cada serviço
                    st.subheader("Gráfico de Atendimentos") #subtítulo
                    grafico = df.set_index("Serviço") #pega o id do servico pra mostrar eles 
                    st.bar_chart(grafico) #comando para exibir um gráfico de barras interativo 
