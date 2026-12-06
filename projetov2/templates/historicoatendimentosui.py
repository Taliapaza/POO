#Criar a página da funcionalidade 

#Primeiro importar:
import streamlit as st
import pandas as pd
from service import Service

class HistoricoAtendimentosUI:
    @staticmethod
    def main():
        st.header("Histórico de Atendimentos") #título

        atendimentos = Service.atendimento_visualizar_historico_cliente(
            #achar a função no service que eu fiz (retorna a lista de atendimentos q é o histórico)
            st.session_state["usuario_id"] #acessar os dados do cliente
        )

        if len(atendimentos) == 0: #se não tiver atendimentos cadastrados
            st.write("Nenhum atendimento realizado")

        else:
            dic = [] #abre uma lista para guardar as informações

            for obj in atendimentos: #varrer os atendimentos
                horario = Service.horario_listar_id( #listar os id's de horário
                    obj.get_id_horario() #usar o id_horário para pegar cada atendimento
                )

                #verificar se o horário foi encontrado
                if horario == None:
                    continue

                servico = Service.servico_listar_id(
                    horario.get_id_servico()
                )

                profissional = Service.profissional_listar_id(
                    horario.get_id_profissional()
                )

                #guardar a descrição e o valor do serviço
                valor = None

                if servico != None:
                    descricao_servico = servico.get_descricao()

                    #verificar como o valor do serviço pode ser recuperado
                    if hasattr(servico, "get_valor"):
                        valor = servico.get_valor()
                    elif hasattr(servico, "get_preco"):
                        valor = servico.get_preco()
                    elif hasattr(servico, "valor"):
                        valor = servico.valor

                else:
                    descricao_servico = "Não encontrado"

                #formatar o valor para aparecer em reais
                if valor != None:
                    try:
                        valor = f"R$ {float(valor):.2f}"
                    except (TypeError, ValueError):
                        valor = str(valor)
                else:
                    valor = "Não disponível"

                #guardar o nome do profissional
                if profissional != None:
                    profissional = profissional.get_nome()
                else:
                    profissional = "Não encontrado"

                dic.append({ #adicionar todas as informações a um dicionário
                    "data": obj.get_data(),
                    "serviço": descricao_servico,
                    "profissional": profissional,
                    "valor do serviço": valor,
                    "queixa principal": obj.get_queixa_principal(),
                    "avaliação": obj.get_avaliacao(),
                    "prescrição": obj.get_prescricao()
                })

            df = pd.DataFrame(dic)

            st.dataframe(df, hide_index=True, use_container_width=True)
