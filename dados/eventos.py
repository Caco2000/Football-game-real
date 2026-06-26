# dados\eventos.py

def verificar_evento_do_dia(dia_atual, tabela_confrontos, id_clube_jogador, meu_atleta):
    """Verifica as ações baseado na tabela global de confrontos cruzados."""
    
    # Converte para string caso o dicionário use chaves em formato texto (ex: "5" em vez de 5)
    dia_chave = str(dia_atual) if str(dia_atual) in tabela_confrontos else dia_atual
    
    # 1. VERIFICAÇÃO DO DIA DE JOGO ATUAL
    if dia_chave in tabela_confrontos:
        confronto = tabela_confrontos[dia_chave]
        
        # Validação de segurança para garantir que é um jogo válido (com 2 times)
        if isinstance(confronto, (list, tuple)) or len(confronto) == 2:
            clube_casa_id, clube_fora_id = confronto
            
            # Compara usando os IDs diretos que vêm da tabela matemática
            if clube_casa_id == id_clube_jogador or clube_fora_id == id_clube_jogador:
                return f"⚽ DIA DE JOGO SEU! Time Casa ID: {clube_casa_id} VS Time Fora ID: {clube_fora_id}. Boa sorte!"
            else:
                return f"🏟️ Rodada da Liga acontecendo: Clube ID {clube_casa_id} contra Clube ID {clube_fora_id} hoje."

    # 2. SISTEMA DE CONCENTRAÇÃO (Checa se há jogo do seu time nos próximos 1 ou 2 dias)
    for dia_futuro, confronto_futuro in tabela_confrontos.items():
        try:
            dia_futuro_num = int(dia_futuro)
        except ValueError:
            continue
            
        if isinstance(confronto_futuro, (list, tuple)) and len(confronto_futuro) == 2:
            casa_id, fora_id = confronto_futuro
            if casa_id == id_clube_jogador or fora_id == id_clube_jogador:
                # Se o jogo é amanhã (dia_atual + 1) ou depois (dia_atual + 2)
                if dia_atual == dia_futuro_num - 1 or dia_atual == dia_futuro_num - 2:
                    return "🛌 Concentração e descanso tático para o próximo jogo do seu clube."

    # 3. DIAS NORMAIS DE TREINO (A cada 3 dias)
    if dia_atual % 3 == 0:
        meu_atleta.treinar_atributos()  # Atleta evolui aqui
        return f"🏋️‍♂️ Dia de Treino ({meu_atleta.tipo_treino})! Seus atributos subiram frações de pontos."
        
    # 4. ROTINA COMUM
    return "📅 Rotina comum de atleta profissional. Nada de novo hoje."