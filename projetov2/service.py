from models.cliente import Cliente         # entidade
from dao_sql.clientedao import ClienteDAO   # persistência
from models.servico import Servico
from dao_sql.servicodao import ServicoDAO
from models.horario import Horario
from dao_sql.horariodao import HorarioDAO
from models.profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from models.atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from datetime import datetime, timedelta

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha, imagem):
        profissionais = Service.profissional_listar()
        clientes = Service.cliente_listar()
        for p in profissionais:
            if email == p.get_email():
                raise ValueError('Email não deve ser igual')
        for c in clientes:
            if email == c.get_email():
                raise ValueError('Email não deve ser igual')
        obj = Cliente(0, nome, email, fone, senha, imagem)
        ClienteDAO().inserir(obj)
    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha, imagem=None):
        if imagem is None:
            cliente_atual = Service.cliente_listar_id(id)
            if cliente_atual is not None:
                imagem = cliente_atual.get_imagem()
        profissionais = Service.profissional_listar()
        clientes = Service.cliente_listar()
        for p in profissionais:
            if email == p.get_email():
                raise ValueError('Email não deve ser igual')
        for c in clientes:
            if id != c.get_id() and email == c.get_email():
                raise ValueError('Email não deve ser igual')
        obj = Cliente(id, nome, email, fone, senha, imagem)
        ClienteDAO().atualizar(obj)
    @staticmethod
    def cliente_excluir(id):
        horarios = Service.horario_listar()
        for c in horarios:
            if id == c.get_id_cliente():
                raise ValueError('Não pode excluir clientes com horário confirmado')
        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_visualizar_servicos(id_cliente):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_cliente() == id_cliente: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h
    
    @staticmethod
    def servico_inserir(descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_descricao() == descricao:
                raise ValueError('Serviço já cadastrado')
        obj = Servico(0, descricao, valor)
        ServicoDAO().inserir(obj)
    @staticmethod
    def servico_listar():
        r = ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao().casefold())
        return r
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)
    @staticmethod
    def servico_atualizar(id, descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_id() != id and obj.get_descricao() == descricao:
                raise ValueError('Descrição já cadastrada em outro serviço')
        obj = Servico(id, descricao, valor)
        ServicoDAO().atualizar(obj)
    @staticmethod
    def servico_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_servico() == id:
                raise ValueError('Serviço já agendado: não é possível excluir')
        ServicoDAO().excluir(id)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        horarios = Service.horario_listar()
        for h in horarios:
            if h.get_id_profissional() == id_profissional:
                if h.get_data() == data:
                    raise ValueError('Não pode haver mais de um horário cadastrado no mesmo momento')
        obj = Horario(0, data)
        obj.set_confirmado(confirmado)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().inserir(obj)
    @staticmethod
    def horario_listar():
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def horario_listar_id(id):
        return HorarioDAO().listar_id(id)
    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        horarios = Service.horario_listar()
        for h in horarios:
            if h.get_id() != id:
                if h.get_id_profissional() == id_profissional:
                    if h.get_data() == data:
                        raise ValueError('Não pode haver mais de um horário cadastrado no mesmo momento para o mesmo profissional')
        obj = Horario(id, data)
        obj.set_confirmado(confirmado)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(obj)
    @staticmethod
    def horario_excluir(id):
        horarios = Service.horario_listar()
        for h in horarios:
            if h.get_id() == id:
                cliente = Service.cliente_listar_id(h.get_id_cliente())
                if cliente != None:
                    raise ValueError('Não pode excluir um horário já agendado por um cliente')
        HorarioDAO().excluir(id)

    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional: r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r

    @staticmethod
    def abrir_agenda(data, horario_inicial, horario_final, intervalo, id_profissional):
        h_inicio, m_inicio = map(int, horario_inicial.split(":"))
        h_final, m_final = map(int, horario_final.split(":"))
        inicial = timedelta(hours=h_inicio, minutes=m_inicio)
        final = timedelta(hours=h_final, minutes=m_final)
        inter = timedelta(minutes=int(intervalo))
        data = datetime.strptime(data, "%d/%m/%Y")
        while inicial <= final:
            data_datetime = data + inicial
            Service.horario_inserir(data_datetime, False, None, None, id_profissional)
            inicial += inter



    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha, imagem):
        profissionais = Service.profissional_listar()
        clientes = Service.cliente_listar()
        for p in profissionais:
            if email == p.get_email():
                raise ValueError('Email não deve ser igual')
        for c in clientes:
            if email == c.get_email():
                raise ValueError('Email não deve ser igual')
        obj = Profissional(0, nome, email, especialidade, senha, imagem)
        ProfissionalDAO().inserir(obj)
    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_especialidade() + obj.get_nome())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha, imagem=None):
        if imagem is None:
            profissional_atual = Service.profissional_listar_id(id)
            if profissional_atual is not None:
                imagem = profissional_atual.get_imagem()
        profissionais = Service.profissional_listar()
        clientes = Service.cliente_listar()
        for p in profissionais:
            if id != p.get_id() and email == p.get_email():
                raise ValueError('Email não deve ser igual')
        for c in clientes:
            if email == c.get_email():
                raise ValueError('Email não deve ser igual')
        obj = Profissional(id, nome, email, especialidade, senha, imagem)
        ProfissionalDAO().atualizar(obj)
    @staticmethod
    def profissional_excluir(id):
        horarios = Service.horario_listar()
        for c in horarios:
            if id == c.get_id_profissional():
                raise ValueError('Não pode excluir profissionais com horário confirmado')
        ProfissionalDAO().excluir(id)
    
    @staticmethod
    def profissional_visualizar_agenda(id_profissional):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_profissional() == id_profissional: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h
    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
        AtendimentoDAO().inserir(obj)
    @staticmethod
    def atendimento_listar():
        r = AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)
    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario):
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario)
        AtendimentoDAO().atualizar(obj)
    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)


    
    
    @staticmethod
    def admin_visualizar_agenda_cliente(id_profissional):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_profissional() == id_profissional: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h

    #Nova Funcionalidade: Histórico de Atendimentos de um Cliente (v2)

    @staticmethod
    def atendimento_visualizar_historico_cliente(id_cliente):
        r = []  # criar uma lista para guardar os atendimentos

        for atendimento in Service.atendimento_listar():
            horario = Service.horario_listar_id(
                atendimento.get_id_horario()
            )

            if horario != None and horario.get_id_cliente() == id_cliente:
                r.append(atendimento)

        r.sort(key=lambda obj: obj.get_data())

        return r

    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234","")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha: return {"id": c.get_id(), "nome": c.get_nome(), "imagem": c.get_imagem()}
        return None
    
    @staticmethod
    def profissional_autenticar(email, senha):
        for p in Service.profissional_listar():
            if p.get_email() == email and p.get_senha() == senha: return {"id": p.get_id(), "nome": p.get_nome(),}
        return None

 

    @staticmethod
    def admin_visualizar_agenda_semana():
        #Pega a data atual -> início do dia: (00:00)
        data_inicio = datetime.now().replace(
            hour=0, minute=0, second=0, microsecond=0
        )

        #limite: sete dias a partir do início de hoje
        #sem limite final 
        data_fim = data_inicio + timedelta(days=7)

        #Pega todos os horários do sistema 
        horarios = Service.horario_listar()

        #Pega só os horários dessa semana 
        resultado = []

        for obj in horarios:
            #ver se tem cliente com esse horário e ver a data tá dentro de 7 dias (a semana)
            if (obj.get_id_cliente() not in [None, 0]
                and data_inicio <= obj.get_data() < data_fim):

                resultado.append(obj)

        #ordenar do menor para o maior
        resultado.sort(key=lambda obj: obj.get_data())
        return resultado

    #totalizar meus atendimentos (cliente)
    @staticmethod
    def atendimento_totalizar_meus_atendimentos(id_profissional, data_inicio, data_fim):
        resultado = {} #dicionario

        if isinstance(data_inicio, datetime):
            data_inicio = data_inicio.date()
        if isinstance(data_fim, datetime):
            data_fim = data_fim.date()

        atendimentos = Service.atendimento_listar() #procurar por todos os atendimentos 

        for atendimento in atendimentos: #percorrer a lista de atendimentos 
            data_atendimento = atendimento.get_data().date() #pega dos atendimentos só a data (sem tempo)

            if data_inicio <= data_atendimento <= data_fim: #verificar se a data de atendimento tá na data que colocou (no intervalo no caso)
                horario = Service.horario_listar_id( #pega o horário do atendimento 
                    atendimento.get_id_horario()
                )

                if horario != None and horario.get_id_profissional() == id_profissional: #ver se o horário é do profissional logado 
                    servico = Service.servico_listar_id( #pega o serviço relacionado ao horário
                        horario.get_id_servico()
                    )

                    if servico != None: 
                        descricao = servico.get_descricao() #pega a descrição do servico

                        #somar mais um atendimento para esse servico
                        if descricao in resultado:
                            resultado[descricao] += 1 #se tiver ocorrencia do servico já 
                        else:
                            resultado[descricao] = 1 #se ainda não tiver nenhum desse servico 

        lista = [] 
        for descricao, quantidade in resultado.items(): #salvar tudo do dicionário em uma lista 
            lista.append({
                "Serviço": descricao,
                "Quantidade": quantidade
            })

        lista.sort(key=lambda obj: obj["Serviço"].casefold()) #ordenar em ordem alfabetica 

        return lista

    @staticmethod
    def totalizar_atendimentos_profissional(data_inicial, data_final):
        
        if isinstance(data_inicial, datetime): #isinstance(): verifica se uma variável pertence a determinado tipo.- .date(): pega somente a parte da data, sem o horário.
            data_inicial = data_inicial.date()
        if isinstance(data_final, datetime):
            data_final = data_final.date()

        profissionais = Service.profissional_listar()#busca os profissionais cadastrados no sistema
        dic = {obj.get_id(): 0 for obj in profissionais} #adiciona os dados em um dicionario

        for atendimento in Service.atendimento_listar():#percorre os atendimentos que há 
            data_atendimento = atendimento.get_data().date()#cria a variavel data atendimento que recebera a data do atendimento
            if data_inicial <= data_atendimento <= data_final: #condição de verificação dose a data esta periodo selecionado
                horario = Service.horario_listar_id(atendimento.get_id_horario())#precisa verificar a pessoa responsavel pelo horario do atendimento
                #atendimento.get_is_horario vai informar o id do horario. o horario listar ira verificar o horario pelo id informado e esse dado será armazenado na variavel

                if horario is not None and horario.get_id_profissional() in dic:#ciração de duas condições. verifica se o horario foi encontrado(nn nulo) 
                                                                                #e se o id do profissional que esta ligado ao horario  esta no dicionario criado
                    dic[horario.get_id_profissional()] += 1 #incrementa em 1 a quantidade de atendimentos do profissional correspondente ao horário.

        return dic


#resolvendo erros: 
    @staticmethod
    def horarios_não_confirmados():
        hoje = datetime.now().date()
        r = []
        for obj in Service.horario_listar():
            if obj.get_data().date() == hoje and obj.get_id_cliente() not in [None, 0] and not obj.get_confirmado():
                r.append(obj)
        return r



#>>>>>>> 78491cd (Implementa totalizar meus atendimentos)
#>>>>>>> 8a497ef43167e6853cb79e5bb2eff329cd7fcfa7
