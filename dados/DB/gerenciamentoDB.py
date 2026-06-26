# dados\DB\gerenciamentoDB.py
import json
import os

class GerenciadorDB:
    def __init__(self):
        self.caminho_base = os.path.dirname(__file__)
        
        self.ARQUIVO_JOGADORES = os.path.join(self.caminho_base, "jogadores.json")
        self.ARQUIVO_CLUBES = os.path.join(self.caminho_base, "clubes.json")
        self.ARQUIVO_LIGAS = os.path.join(self.caminho_base, "ligas.json")
        self.ARQUIVO_COPAS = os.path.join(self.caminho_base, "copas.json")
        self.TEMPLATE_NOVO_JOGO = os.path.join(self.caminho_base, "novo_jogo_template.json")
        
        # 🌟 CACHE EM MEMÓRIA: Evita ler o HD/SSD centenas de vezes por segundo
        self._cache_jogadores = None
        self._cache_clubes = None
        self._cache_ligas = None

        self._inicializar_arquivos()

    def _inicializar_arquivos(self):
        # 1. Garante primeiro os arquivos secundários vazios
        for arquivo in [self.ARQUIVO_CLUBES, self.ARQUIVO_LIGAS, self.ARQUIVO_COPAS]:
            if not os.path.exists(arquivo) or os.path.getsize(arquivo) == 0:
                with open(arquivo, 'w', encoding='utf-8') as f:
                    json.dump({}, f, indent=4, ensure_ascii=False)

        # 2. SISTEMA DE NOVO JOGO AUTOMÁTICO PARA O JOGADOR PRINCIPAL
        if not os.path.exists(self.ARQUIVO_JOGADORES) or os.path.getsize(self.ARQUIVO_JOGADORES) == 0:
            if os.path.exists(self.TEMPLATE_NOVO_JOGO):
                with open(self.TEMPLATE_NOVO_JOGO, 'r', encoding='utf-8') as f:
                    template_data = json.load(f)
                banco_inicial_jogadores = {"1": template_data}
            else:
                banco_inicial_jogadores = {}

            with open(self.ARQUIVO_JOGADORES, 'w', encoding='utf-8') as f:
                json.dump(banco_inicial_jogadores, f, indent=4, ensure_ascii=False)

        # Carrega os dados do disco para a memória RAM logo na inicialização
        self._cache_jogadores = self._ler_json(self.ARQUIVO_JOGADORES)
        self._cache_clubes = self._ler_json(self.ARQUIVO_CLUBES)
        self._cache_ligas = self._ler_json(self.ARQUIVO_LIGAS)

    def _ler_json(self, arquivo):
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _salvar_json(self, arquivo, dados):
        try:
            with open(arquivo, 'w', encoding='utf-8') as f:
                json.dump(dados, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Erro crítico ao salvar arquivo físico: {e}")

    # ==========================================
    # OPERAÇÕES DE JOGADORES (USANDO CACHE)
    # ==========================================
    def obter_jogador_por_id(self, jogador_id):
        if self._cache_jogadores is None:
            self._cache_jogadores = self._ler_json(self.ARQUIVO_JOGADORES)
        return self._cache_jogadores.get(str(jogador_id), None)

    def salvar_jogador(self, jogador_id, dados_jogador):
        if self._cache_jogadores is None:
            self._cache_jogadores = self._ler_json(self.ARQUIVO_JOGADORES)
        
        # 1. Atualiza instantaneamente o cache na memória RAM (Zero lentidão)
        self._cache_jogadores[str(jogador_id)] = dados_jogador
        
        # 2. Grava no disco em background de forma segura
        self._salvar_json(self.ARQUIVO_JOGADORES, self._cache_jogadores)
    
    # ==========================================
    # OPERAÇÕES DE CLUBES E LIGAS (USANDO CACHE)
    # ==========================================
    def obter_todos_clubes(self):
        if self._cache_clubes is None:
            self._cache_clubes = self._ler_json(self.ARQUIVO_CLUBES)
        return self._cache_clubes

    def obter_clube_por_id(self, clube_id):
        clubes = self.obter_todos_clubes()
        return clubes.get(str(clube_id), None)

    def obter_liga_por_id(self, liga_id):
        if self._cache_ligas is None:
            self._cache_ligas = self._ler_json(self.ARQUIVO_LIGAS)
        return self._cache_ligas.get(str(liga_id), None)