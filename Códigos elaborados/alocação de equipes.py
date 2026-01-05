class Equipe:
    def __init__(self, id):
        self.id = id            # Identificador único da equipe
        self.horas = 0          # Total de horas que essa equipe trabalhou
        self.livre_em = 0       # Quando a equipe estará livre novamente

    def __str__(self):
        return f"Equipe {self.id}: {self.horas} horas"


class Projeto:
    def __init__(self, etapas):
        self.etapas = etapas    # Lista com a duração de cada etapa do projeto
        self.horas = 0          # Tempo total acumulado


class Sistema:
    def __init__(self, equipes, projetos):
        self.equipes = equipes                              # Lista de objetos Equipe
        self.projetos = projetos                            # Lista de objetos Projeto
        self.etapas_em_andamento = [0] * len(projetos)      # Qual etapa está sendo processada em cada projeto
        self.historico = {}                                 # Guarda: (proj_idx, etapa_idx) -> (equipe_id, início, fim)

    def selecionar_equipe(self, tempo=0, tempo_max=1000):
        if tempo > tempo_max:
            return  # Condição de parada se o tempo máximo for ultrapassado

        terminou = True  # Verifica se todos os projetos foram concluídos

        for proj_idx, projeto in enumerate(self.projetos):
            etapa_idx = self.etapas_em_andamento[proj_idx]

            if etapa_idx >= len(projeto.etapas):
                continue  # Esse projeto já está completo

            terminou = False  # Ainda há etapas a alocar

            # Verifica se pode iniciar a próxima etapa (ou é a primeira, ou a anterior terminou)
            if etapa_idx == 0 or self.historico[(proj_idx, etapa_idx - 1)][2] <= tempo:
                # Pega as equipes que estão livres nesse tempo
                equipes_livres = [e for e in self.equipes if e.livre_em <= tempo]

                if equipes_livres:
                    # Seleciona a equipe com menor carga de trabalho (horas acumuladas)
                    equipe = min(equipes_livres, key=lambda e: e.horas)

                    duracao = projeto.etapas[etapa_idx]
                    inicio = tempo
                    fim = inicio + duracao

                    # Salva o histórico da execução dessa etapa
                    self.historico[(proj_idx, etapa_idx)] = (equipe.id, inicio, fim)

                    # Atualiza os dados da equipe e projeto
                    equipe.horas += duracao
                    equipe.livre_em = fim
                    self.etapas_em_andamento[proj_idx] += 1

                    # Chama recursivamente com o mesmo tempo, pois outra etapa pode estar disponível
                    self.selecionar_equipe(tempo, tempo_max)
                    return  # Após a chamada recursiva, encerra o loop atual

        # Se ainda há etapas a serem feitas, avança o tempo
        if not terminou:
            self.selecionar_equipe(tempo + 1, tempo_max)

    def imprimir_resultado(self):
        for i, projeto in enumerate(self.projetos):
            print(f"Projeto {i + 1}")
            for j in range(len(projeto.etapas)):
                equipe, inicio, fim = self.historico[(i, j)]
                print(f"Etapa {j + 1} {equipe} {inicio} {fim}")
        for equipe in self.equipes:
            print(f"Equipe {equipe.id} {equipe.horas} horas")


def main():
    # Lê número de equipes e projetos
    num_equipes = int(input())
    num_projetos = int(input())

    # Lê os tempos das etapas de cada projeto
    projetos = []
    for _ in range(num_projetos):
        etapas = list(map(int, input().split()))
        projetos.append(Projeto(etapas))

    # Cria a lista de equipes
    equipes = [Equipe(i + 1) for i in range(num_equipes)]

    # Cria e executa o sistema de alocação
    sistema = Sistema(equipes, projetos)
    sistema.selecionar_equipe()
    sistema.imprimir_resultado()


if __name__ == "__main__":
    main()
