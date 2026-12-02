import streamlit as st
from datetime import datetime
from service import Service
from pandas import pd

class TotalizarAtendimentoProfissionalUI():

    def main():
        st.header('Totalizar Atendimentos Profissional')
        data_inicial = st.date_input('Data inicial')
        data_final = st.date_input('Data final')
        lista_prof = Service.totalizar_atendimentos(data_inicial, data_final)
        profissionais = Service.totalizar_listar()
        if data_inicial <= data_final:
            list_prof = Service.totalizar_atendimentos(data_inicial, data_final)
            if len(profissionais) == 0: st.write('Nenhum profissional cadastrado')
            else:
                dados = []

                for p in profissionais:
                    dados.append({'Profissional': p.get_nome(), 'Totalizar atendimentos': list_prof.get(p.get_id(), 0)})

                df = pd.DataFrame(dados)
                st.dataframe(df, hide_index=True)
                st.subheader('Tabela de atendimentos')
                df_grafico = df.set_idex('Profissional')

                st.bar_chart(
                    df_grafico['Totalizar atendimentos']
                )

        else:
            st.error('A data inicial deve ser anterior ou igual à data final.')