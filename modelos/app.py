#app.py

from restaurante import Restaurante

restaurante_babayaga = Restaurante("Babayaga", "self service")

restaurante_babayaga.avaliar_reastaurante(3,"tanaka","barata na comida")

def main():
    Restaurante.listar_restaurantes()





if __name__ == "__main__":
    main()