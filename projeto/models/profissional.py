class Profissional:
    def __init__(self, id, nome, email, especialidade, senha, imagem):#adição de atributo imagem ao profissional
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_especialidade(especialidade)
        self.set_senha(senha)
        self.set_imagem(imagem)
   
    def set_id(self, id):
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_nome(self, nome):
        if nome == "": raise ValueError("Nome deve ser informado")
        self.__nome = nome

    def set_email(self, email):
            if email == "": raise ValueError("E-mail deve ser informado")
            self.__email = email

    def set_especialidade(self, especialidade):
            if especialidade == "": raise ValueError("Especialidade deve ser informada")
            self.__especialidade = especialidade
   
    def set_senha(self, senha):
        if senha == "": raise ValueError("Senha deve ser informada")
        self.__senha = senha

    def set_imagem(self,imagem):
        self.__imagem = imagem

    def get_id(self) : return self.__id
    def get_nome(self) : return self.__nome
    def get_email(self) : return self.__email
    def get_especialidade(self) : return self.__especialidade
    def get_senha(self) : return self.__senha
    def get_imagem(self): return self.__imagem

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__especialidade} - {self.__imagem}"
   
    def to_json(self):
        return { "id":self.__id, "nome":self.__nome, "email":self.__email, "especialidade":self.__especialidade, "senha":self.__senha, "imagem":self.__imagem}
   
    def to_dict(self):
        return { "id":self.__id, "nome":self.__nome, "email":self.__email, "especialidade":self.__especialidade, "imagem":self.__imagem }
   
    @staticmethod
    def from_json(dic):
        return Profissional(dic["id"], dic["nome"], dic["email"], dic["especialidade"], dic["senha"], dic["imagem"])