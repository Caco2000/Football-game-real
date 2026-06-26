# liga.py
import random

class Liga:
    def __init__(self, liga_id=None, nome=""):
        self.id = liga_id
        self.nome = nome
        self.pais = ""
        self.clubes_participantes = []  # Lista de IDs numéricos vindos do JSON
        self.rodada_atual = 1
        self.tabela_classificacao = {}
        self.calendario_confrontos = {}

    def importar_de_dict(self, dados):
        """Preenche a liga com os dados vindos do JSON"""
        if not dados: return
        self.id = dados.get("id")
        self.nome = dados.get("nome", "")
        self.pais = dados.get("pais", "")
        self.clubes_participantes = dados.get("clubes_participantes", [])
        self.rodada_atual = dados.get("rodada_atual", 1)
        self.tabela_classificacao = dados.get("tabela_classificacao", {})

    def gerar_tabela_campeonato(self):
        """
        Gera as 38 rodadas espelhadas de forma que o calendário de todos 
        os clubes bata matematicamente nas mesmas datas da liga usando IDs do JSON.
        """
        # CORREÇÃO 1: Usa a lista de IDs numéricos que veio direto do JSON
        lista_clubes = list(self.clubes_participantes)
        num_clubes = len(lista_clubes)
        
        # Validação de segurança caso a liga esteja vazia no JSON
        if num_clubes < 2:
            return

        # Inicializa ou limpa o calendário
        self.calendario_confrontos = {}
        
        # O ano começa as rodadas a partir do dia 95 (Abril), de 7 em 7 dias
        dia_inicial = 95
        dias_das_rodadas = [dia_inicial + (r * 7) for r in range(38)]
        
        # Algoritmo de Berger (Turnos de pontos corridos)
        for rodada in range(19):
            dia_turno = dias_das_rodadas[rodada]
            dia_returno = dias_das_rodadas[rodada + 19]
            
            # CORREÇÃO 2: Como acontecem vários jogos no mesmo dia da rodada, 
            # inicializamos uma lista vazia para aquele dia do ano se ela não existir
            if dia_turno not in self.calendario_confrontos:
                self.calendario_confrontos[dia_turno] = []
            if dia_returno not in self.calendario_confrontos:
                self.calendario_confrontos[dia_returno] = []
            
            for i in range(num_clubes // 2):
                casa_id = lista_clubes[i]
                fora_id = lista_clubes[num_clubes - 1 - i]
                
                # Turno (Mando invertido no Returno)
                if rodada % 2 == 0:
                    # Adiciona (.append) o confronto (ID_CASA, ID_FORA) na lista do dia
                    self.calendario_confrontos[dia_turno].append((casa_id, fora_id))
                    self.calendario_confrontos[dia_returno].append((fora_id, casa_id))
                else:
                    self.calendario_confrontos[dia_turno].append((fora_id, casa_id))
                    self.calendario_confrontos[dia_returno].append((casa_id, fora_id))
                    
            # Rotaciona os clubes na lista para a próxima rodada (fixando o primeiro)
            lista_clubes = [lista_clubes[0]] + [lista_clubes[-1]] + lista_clubes[1:-1]

class Copa:
    def __init__(self, id_copa, nome):
        self.id = id_copa
        self.nome = nome
        # Deixamos o espaço pronto para as chaves de mata-mata no futuro