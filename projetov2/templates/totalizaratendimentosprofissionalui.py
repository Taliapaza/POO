import streamlit as st
import pandas as pd
from datetime import date
from service import Service

class TotalizarAtendimentoProfissionalUI():

    def main():
        st.header('Totalizar Atendimentos dos Profissionais')
        #informa o intervalo de tempo 
        data_inicial = st.date_input('Informe a data inicial', date.today(), key="data_inicial") #inicio
        data_final = st.date_input('Informe a data final', date.today(), key="data_final") #fim
        if data_inicial <= data_final:#estabelecer condição

            lista_profissional = Service.totalizar_atendimentos_profissional(data_inicial, data_final)#responsavel pela busca da quantidade de atendimento do profissional
            profissionais = Service.profissional_listar()#armazena os profissionais

            if len(profissionais) == 0: #verifica se tem algum profissional cadastrado
                st.write('Nenhum profissional cadastrado')

            else:
                dados = []#lista responsavel por armazenar os dados do profissional e quantidade de atendimento

                for p in profissionais:#ultilizar for para pegar esses dados e adicionar na lista de dados
                    dados.append({ #para cada profissional, adiciona um dicionário à lista com nome e total de atendimento
                        'Profissional': p.get_nome(),
                        'Totalizar atendimentos': lista_profissional.get(p.get_id(), 0)#pega o id do profissional e o total de atendimento desse profissional zero caso nn encontre nenhum atendimento
                    })

                df = pd.DataFrame(dados)

                st.subheader('Tabela de atendimentos')
                st.dataframe(df, hide_index=True)#exibe os dados em formato de tabela.

                st.subheader('Gráfico de atendimentos')

                df_grafico = df.set_index('Profissional') #define a coluna Profissional como identificação das linhas da tabela.

                st.bar_chart(
                    df_grafico['Totalizar atendimentos']
                )#st.bar_chart(): cria um gráfico de barras.
                #df_grafico['Totalizar atendimentos']: seleciona somente a coluna que contém a quantidade de atendimentos.
        else:
            st.error('A data inicial deve ser menor que a data final.')
