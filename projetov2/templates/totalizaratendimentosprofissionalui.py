import streamlit as st
import pandas as pd
from datetime import date
from service import Service

class TotalizarAtendimentoProfissionalUI():

    def main():
        st.header('Totalizar Atendimentos dos Profissionais')

        data_inicial = st.date_input('Informe a data inicial', date.today(), key="data_inicial") #inicio
        data_final = st.date_input('Informe a data final', date.today(), key="data_final") #fim
        if data_inicial <= data_final:
            lista_profissional = Service.totalizar_atendimentos_profissional(data_inicial, data_final)

            profissionais = Service.profissional_listar()

            if len(profissionais) == 0:
                st.write('Nenhum profissional cadastrado')

            else:
                dados = []

                for p in profissionais:
                    dados.append({
                        'Profissional': p.get_nome(),
                        'Totalizar atendimentos': lista_profissional.get(p.get_id(), 0)
                    })

                df = pd.DataFrame(dados)

                st.subheader('Tabela de atendimentos')
                st.dataframe(df, hide_index=True)

                st.subheader('Gráfico de atendimentos')

                df_grafico = df.set_index('Profissional')

                st.bar_chart(
                    df_grafico['Totalizar atendimentos']
                )

        else:
            st.error('A data inicial deve ser anterior ou igual à data final.')
