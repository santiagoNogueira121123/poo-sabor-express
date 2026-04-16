from avaliacao import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self._avalicao = []
        self._ativo = False  
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self.categoria}'    

    @classmethod 
    def listar_restaurantes(cls):
        print(f"{'Nome do Restaurante'.ljust(25)} | {'Categoria'.ljust(20)} | {'Avaliação'.ljust(15)} | {'Status'}")
        
        for restaurante in cls.restaurantes:
            # Formatamos a média para string primeiro para poder usar o .ljust()
            media_str = f"{restaurante.media_avaliacao:.1f}"
            
            # Aplicamos o mesmo ljust em cada campo correspondente
            print(f"{restaurante.nome.ljust(25)} | "
                  f"{restaurante.categoria.ljust(20)} | "
                  f"{media_str.ljust(15)} | "
                  f"{restaurante.ativo}")

    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'

    def alterar_status(self):
        self._ativo = not self._ativo


    def avaliar_reastaurante(self, nota, cliente, comentario):
        avaliacao = Avaliacao(nota, cliente, comentario)
        self._avalicao.append(avaliacao)

    @property
    def media_avaliacao(self):
        if not self._avalicao:
            return 0
        total = sum(av.nota for av in self._avalicao)
        return total / len(self._avalicao)