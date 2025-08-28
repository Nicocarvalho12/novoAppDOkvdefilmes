import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.lang import Builder

class FilmeApp(App):
    def build(self):
        Builder.load_file("meuAPP.kv")
        sm = ScreenManager(transition=FadeTransition(duration=0.6))
        sm.add_widget(TelaBoasVindas(name='tela_boasvindas'))
        sm.add_widget(TelaFilmes(name='tela_filmes'))
        return sm
# Tela de Boas-vindas
class TelaBoasVindas(Screen):
    def ir_para_filmes(self):
        nome = self.ids.input_nome.text.strip()
        if not nome:
            self.ids.label_erro.text = "Por favor, digite seu nome."
            return
        self.manager.get_screen('tela_filmes').set_nome(nome)
        self.manager.current = 'tela_filmes'

# Tela de Sugestão de Filmes
class TelaFilmes(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.nome_usuario = ""

    def set_nome(self, nome):
        self.nome_usuario = nome
        self.ids.label_boasvindas.text = f"Opa {nome}! Escolha um gênero de filme:"

    def sugerir_filme(self):
        nome = self.nome_usuario
        genero = self.ids.spinner_genero.text

        filmes = {
            "Ação": [("Matrix", 1999), ("John Wick", 2014), ("Gladiador", 2000),
                     ("Mad Max: Estrada da Fúria", 2015), ("Duro de Matar", 1988)],
            "Comédia": [("Se Beber, Não Case!", 2009), ("As Branquelas", 2004), ("O Máskara", 1994),
                        ("Superbad", 2007), ("Click", 2006)],
            "Animação": [("Toy Story", 1995), ("Shrek", 2001), ("Procurando Nemo", 2003),
                         ("Divertida Mente", 2015), ("Up: Altas Aventuras", 2009)],
            "Terror": [("Invocação do Mal", 2013), ("O Iluminado", 1980), ("It: A Coisa", 2017),
                       ("Atividade Paranormal", 2007), ("Pânico", 1996)],
            "Romance": [("Titanic", 1997), ("Diário de uma Paixão", 2004), ("Como Eu Era Antes de Você", 2016),
                        ("A Culpa é das Estrelas", 2014), ("Simplesmente Acontece", 2014)],
            "Ficção Científica": [("Interestelar", 2014), ("A Origem", 2010), ("De Volta para o Futuro", 1985),
                                  ("Blade Runner", 1982), ("O Quinto Elemento", 1997)],
            "Drama": [("O Poderoso Chefão", 1972), ("Um Sonho de Liberdade", 1994), ("Clube da Luta", 1999),
                      ("Forrest Gump", 1994), ("O Menino do Pijama Listrado", 2008)],
        }

        if genero not in filmes or genero == "Escolha um gênero":
            self.ids.label_resultado.text = "Escolha um gênero de filme."
            self.ids.resultado.text = ""
            return

        filme, ano = random.choice(filmes[genero])
        self.ids.label_resultado.text = f"Sua sugestão de filme de {genero}: {filme} ({ano})."
        self.ids.resultado.text = f"Aproveite o filme {nome}!"

    def limpar(self):
        self.ids.spinner_genero.text = "Escolha um gênero"
        self.ids.label_resultado.text = ""
        self.ids.resultado.text = ""


class FilmeApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition(duration=0.6))
        sm.add_widget(TelaBoasVindas(name='tela_boasvindas'))
        sm.add_widget(TelaFilmes(name='tela_filmes'))
        return sm

if __name__ == '__main__':
    FilmeApp().run()
