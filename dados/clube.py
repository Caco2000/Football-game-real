# clube.py
import random

class Clube:
    def __init__(self,clube_id=0 ,nome="", reputacao=0, salario_base=0):
        self.clube_id = clube_id
        self.nome = nome
        self.reputacao = reputacao  # Pontuação de força (ex: 500, 7500)
        self.salario_base = salario_base  # Vinculado ao poder financeiro do JSON
        self.liga_id = None  # Armazena a qual liga este clube pertence no banco
        self.jogadores_ids = []

    def importar_de_dict(self, dados):
        """Preenche o clube com os dados vindos do JSON"""
        if not dados: return
        # Tradução exata das chaves do seu arquivo JSON
        self.clube_id = dados.get("clube_id")
        self.nome = dados.get("nome", "")
        self.reputacao = dados.get("reputacao", 0)
        self.salario_base = dados.get("saldo_base", 0)
        self.liga_id = dados.get("liga_id")
        self.jogadores_ids = dados.get("jogadores_ids", [])

    def gerar_calendario_anual(self):
        """
        Gera os dias exatos das 38 rodadas do campeonato.
        O ano começa no dia 1 (Janeiro). Abril começa por volta do dia 91.
        Vamos espalhar as 38 partidas a cada 7 dias a partir do dia 95.
        """
        dias_de_jogo = []
        dia_inicial_liga = 95 # Começo de Abril
        
        for rodada in range(38):
            # Adiciona o dia do jogo (uma partida a cada 7 dias)
            dia_jogo = dia_inicial_liga + (rodada * 7)
            dias_de_jogo.append(dia_jogo)
            
        return dias_de_jogo