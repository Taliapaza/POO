from dao_sql.dao import DAO
from models.cliente import Cliente

class ClienteDAO(DAO):
    def inserir(self, obj):
        self.abrir()
        sql = ''' 
            INSERT INTO cliente (nome, email, fone, senha, imagem) 
            VALUES (?, ?, ?, ?, ?)
        '''#insere um novo registro.
        self.execute(sql, (obj.get_nome(), obj.get_email(), obj.get_fone(), obj.get_senha(), obj.get_imagem()))#executa o comando e envia os dados.
        self.fechar()#fecha a conexão.

    def listar(self):
        self.abrir()# abre a conexão com o banco e sql guarda o comando sql.
        sql = 'SELECT * FROM cliente'#seleciona todos os dados da tabela cliente
        cursor = self.execute(sql)#executa o comando
        rows = cursor.fetchall()#Recupera todos os registros
        objs = [Cliente(id, nome, email, fone, senha, imagem) for (id, nome, email, fone, senha, imagem) in rows]#Transforma os registros em objetos. o método devolve todos os clientes como objetos Python.
        self.fechar()
        return objs

    def listar_id(self, id):
        self.abrir()
        sql = 'SELECT * FROM cliente WHERE id = ?' #where estabelece a condição
        cursor = self.execute(sql, (id,))#executa a consulta
        row = cursor.fetchone()#Recupera todos o registro
        obj = Cliente(*row) if row else None #if row verifica se encontrou algum cliente.Cliente(*row): cria um objeto Cliente utilizando os dados encontrados.else None: se não encontrar nenhum cliente, retorna None.
        self.fechar()
        return obj

    def atualizar(self, obj):
        self.abrir()
        sql = '''
            UPDATE cliente SET nome=?, email=?, fone=?, senha=?, imagem=?
            WHERE id=?
        '''
        self.execute(sql, (obj.get_nome(), obj.get_email(), obj.get_fone(), obj.get_senha(), obj.get_id(), obj.get_imagem()))
        self.fechar()

    def excluir(self, id):
        self.abrir()
        sql = 'DELETE FROM cliente WHERE id=?'
        self.execute(sql, (id,))
        self.fechar()