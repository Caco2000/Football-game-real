# jogador.py

class Jogador:
    # MATRIZ GLOBAL DE TREINOS (Otimizada na memória da classe)
    # Define apenas o que cada foco tático adiciona de ganho
    MATRIZ_TREINOS = {
        "Equilibrado": {
            # Tratado via código de forma genérica para todos os atributos de linha
        },
        "Artilheiro (Fox in the Box)": {
            "finalizacao": 0.22, "atencao_ofensiva": 0.18, "cabeceio": 0.15, "controle_bola": 0.04
        },
        "Falso 9": {
            "velocidade": 0.18, "drible": 0.15, "controle_bola": 0.15, "atencao_ofensiva": 0.12, "passe_rasteiro": 0.10
        },
        "Segundo Atacante (Creative Playmaker)": {
            "passe_rasteiro": 0.18, "passe_alto": 0.15, "controle_bola": 0.15, "drible": 0.12, "atencao_ofensiva": 0.10
        },
        "Orquestrador (Orchestrator)": {
            "passe_rasteiro": 0.25, "controle_bola": 0.20, "equilibrio": 0.15, "passe_alto": 0.10
        },
        "Segundo Volante (Box-to-Box)": {
            "resistencia": 0.25, "desarme": 0.15, "atencao_defensiva": 0.12, "atencao_ofensiva": 0.10, "contato_fisico": 0.10
        },
        "Destruidor (Destroyer)": {
            "desarme": 0.25, "agressividade": 0.22, "atencao_defensiva": 0.18, "contato_fisico": 0.15
        },
        "Especialista em Cruzamento (Cross Specialist)": {
            "cruzamento": 0.30, "passe_alto": 0.20, "drible": 0.12, "velocidade": 0.10
        },
        "Ponta de Lança (Hole Player)": {
            "velocidade": 0.25, "atencao_ofensiva": 0.20, "finalizacao": 0.15, "drible": 0.10
        },
        "Clássico Nº 10 (Classic Nº 10)": {
            "passe_rasteiro": 0.28, "chute_falta": 0.20, "controle_bola": 0.20, "velocidade": 0.01
        },
        "Zagueiro Ofensivo (Extra Frontman)": {
            "atencao_ofensiva": 0.18, "cabeceio": 0.18, "saltar": 0.15, "desarme": 0.10
        },
        "Defensor Criativo (Build Up)": {
            "passe_alto": 0.25, "passe_rasteiro": 0.18, "atencao_defensiva": 0.15, "desarme": 0.12
        },
        "Lateral Ofensivo (Full-back Finisher)": {
            "finalizacao": 0.18, "velocidade": 0.18, "cruzamento": 0.15, "drible": 0.12
        },
        "Especialista em Sobreposição (Overlapping Run)": {
            "velocidade": 0.28, "cruzamento": 0.22, "resistencia": 0.20
        },
        "Goleiro Ofensivo (Offensive Goalkeeper)": {
            "gk_alcance": 0.25, "gk_reflexo": 0.20, "passe_alto": 0.15
        },
        "Goleiro Defensivo (Defensive Goalkeeper)": {
            "gk_atencao": 0.28, "gk_encaixe": 0.24, "gk_reflexo": 0.20
        }
    }

    def __init__(self, nome=""):
        self.id = 0
        self.nome = nome
        self.idade = 16
        self.dinheiro = 0
        self.clube_id = None  # Sincronizado com o JSON numérico
        self.dia_atual = 1 
        self.posicao = "ATA"
        self.gols_temporada = 0
        self.assistencias_temporada = 0
        self.tipo_treino = "Equilibrado"
        
        # Atributos de Linha
        self.atencao_ofensiva = 40
        self.finalizacao = 40
        self.chute_falta = 40
        self.drible = 40
        self.controle_bola = 40
        self.equilibrio = 40
        self.cabeceio = 40
        self.saltar = 40
        self.atencao_defensiva = 40
        self.desarme = 40
        self.agressividade = 40
        self.passe_rasteiro = 40
        self.passe_alto = 40
        self.cruzamento = 40
        self.velocidade = 40
        self.contato_fisico = 40
        self.resistencia = 100
        
        # Atributos de Goleiro
        self.gk_atencao = 40
        self.gk_encaixe = 40
        self.gk_reflexo = 40
        self.gk_alcance = 40

        self.tipo_treino = "Equilibrado"
        
        self._acumulador_treino = {attr: 0.0 for attr in [
            "atencao_ofensiva", "finalizacao", "chute_falta", "drible", "controle_bola",
            "equilibrio", "cabeceio", "saltar", "atencao_defensiva", "desarme",
            "agressividade", "passe_rasteiro", "passe_alto", "cruzamento", "velocidade",
            "contato_fisico", "gk_atencao", "gk_encaixe", "gk_reflexo", "gk_alcance"
        ]}

    def exportar_para_dict(self):
        """Transforma todos os dados atuais do jogador em um dicionário para o JSON."""
        return {
            "id": self.id,
            "nome": self.nome,
            "idade": self.idade,
            "dinheiro": self.dinheiro,
            "clube_id": self.clube_id,
            "dia_atual": self.dia_atual,
            "posicao": self.posicao,
            "gols_temporada": self.gols_temporada,
            "assistencias_temporada": self.assistencias_temporada,
            "tipo_treino": self.tipo_treino,
            # Atributos de Linha
            "atencao_ofensiva": self.atencao_ofensiva,
            "finalizacao": self.finalizacao,
            "chute_falta": self.chute_falta,
            "drible": self.drible,
            "controle_bola": self.controle_bola,
            "equilibrio": self.equilibrio,
            "cabeceio": self.cabeceio,
            "saltar": self.saltar,
            "atencao_defensiva": self.atencao_defensiva,
            "desarme": self.desarme,
            "agressividade": self.agressividade,
            "passe_rasteiro": self.passe_rasteiro,
            "passe_alto": self.passe_alto,
            "cruzamento": self.cruzamento,
            "velocidade": self.velocidade,
            "contato_fisico": self.contato_fisico,
            "resistencia": self.resistencia,
            # Atributos de Goleiro
            "gk_atencao": self.gk_atencao,
            "gk_encaixe": self.gk_encaixe,
            "gk_reflexo": self.gk_reflexo,
            "gk_alcance": self.gk_alcance,
            # Dicionário do acumulador
            "_acumulador_treino": self._acumulador_treino
        }

    def importar_de_dict(self, dados):
        """Preenche o objeto do jogador com os dados vindos do arquivo JSON."""
        if not dados: return
        self.id = dados.get("id")
        self.nome = dados.get("nome", "")
        self.idade = dados.get("idade", 16)
        self.dinheiro = dados.get("dinheiro", 0)
        self.clube_id = dados.get("clube_id")  # Lê "clube_id" corretamente do JSON
        self.dia_atual = dados.get("dia_atual", 1)
        self.posicao = dados.get("posicao", "ATA")
        self.gols_temporada = dados.get("gols_temporada", 0)
        self.assistencias_temporada = dados.get("assistencias_temporada", 0)
        self.tipo_treino = dados.get("tipo_treino", "Equilibrado")
        
        # Loop dinâmico para importar todos os atributos numéricos listados no JSON
        campos_atributos = [
            "atencao_ofensiva", "finalizacao", "chute_falta", "drible", "controle_bola",
            "equilibrio", "cabeceio", "saltar", "atencao_defensiva", "desarme", "agressividade",
            "passe_rasteiro", "passe_alto", "cruzamento", "velocidade", "contato_fisico", "resistencia",
            "gk_atencao", "gk_encaixe", "gk_reflexo", "gk_alcance"
        ]
        for campo in campos_atributos:
            setattr(self, campo, dados.get(campo, 40))
            
        self._acumulador_treino = dados.get("_acumulador_treino", {})

    def salvar_no_banco(self, gerenciador_db):
        """Chama o gerenciador para salvar o estado atual no arquivo JSON."""
        dados_dit = self.exportar_para_dict()
        gerenciador_db.salvar_jogador(self.id, dados_dit)

    def carregar_do_banco(self, gerenciador_db):
        """Chama o gerenciador para carregar os dados salvos do JSON para o objeto."""
        dados_salvos = gerenciador_db.obter_jogador_por_id(self.id)
        if dados_salvos:
            self.importar_de_dict(dados_salvos)

    @property
    def overall(self):
        """Calcula o Overall dinamicamente."""
        if self.posicao in ["GOL", "GK"]:
            atributos = [self.gk_atencao, self.gk_encaixe, self.gk_reflexo, self.gk_alcance]
        else:
            atributos = [
                self.atencao_ofensiva, self.finalizacao, self.chute_falta,
                self.drible, self.controle_bola, self.equilibrio,
                self.cabeceio, self.saltar, self.atencao_defensiva, self.desarme, self.agressividade,
                self.passe_rasteiro, self.passe_alto, self.cruzamento,
                self.velocidade, self.contato_fisico
            ]
        
        media_base = sum(atributos) / len(atributos)
        over_final = media_base * 1.05 if media_base >= 90 else (media_base * 1.02 if media_base >= 80 else media_base)
        return min(max(round(over_final), 40), 105)

    def converter_dia_para_mes(self):
        meses = [
            ("Janeiro", 31), ("Fevereiro", 28), ("Março", 31), ("Abril", 30),
            ("Maio", 31), ("Junho", 30), ("Julho", 31), ("Agosto", 31),
            ("Setembro", 30), ("Outubro", 31), ("Novembro", 30), ("Dezembro", 31)
        ]
        dia_restante = self.dia_atual
        for nome_mes, qtd_dias in meses:
            if dia_restante <= qtd_dias:
                return f"{dia_restante} de {nome_mes}"
            dia_restante -= qtd_dias
        return "31 de Dezembro"

    def passar_um_dia(self):
        self.dia_atual += 1
        if self.dia_atual > 365:
            self.dia_atual = 1
            self.idade += 1

    def treinar_atributos(self):
        """Aplica ganho fracionado de forma otimizada O(1) usando tabelas de dispersão."""
        
        # Busca direta no dicionário de configurações da classe
        modificadores = self.MATRIZ_TREINOS.get(self.tipo_treino, {})
        
        # Caso especial do treino Equilibrado (distribui 0.08 para todos de linha)
        if self.tipo_treino == "Equilibrado":
            for attr in self._acumulador_treino:
                if not attr.startswith("gk_"):
                    self._atualizar_fracao(attr, 0.08)
        else:
            # Varre apenas os atributos específicos do foco atual de forma direta
            for attr, ganho in modificadores.items():
                self._atualizar_fracao(attr, ganho)

    def _atualizar_fracao(self, attr, ganho):
        """Método auxiliar interno para computar as somas decimais e o teto."""
        if attr in self._acumulador_treino:
            self._acumulador_treino[attr] += ganho
            if self._acumulador_treino[attr] >= 1.0:
                valor_atual = getattr(self, attr)
                if valor_atual < 100:
                    setattr(self, attr, valor_atual + 1)
                self._acumulador_treino[attr] -= 1.0