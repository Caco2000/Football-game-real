# main.py
import flet as ft
import asyncio 

from dados.DB.gerenciamentoDB import GerenciadorDB
from dados.jogador import Jogador
from dados.clube import Clube
from dados.liga import Liga 

from dados.eventos import verificar_evento_do_dia
from tela_MC import carregar_tela_carreira

def main(page: ft.Page):

    LARGURA_CELULAR = 400
    ALTURA_CELULAR = 800
    # Configurações de Janela para o Desktop (PC)
    page.window.min_width = LARGURA_CELULAR
    page.window.max_width = LARGURA_CELULAR
    page.window.min_height = ALTURA_CELULAR
    page.window.max_height = ALTURA_CELULAR
    page.window_resizable = False    
    page.title = "Football Career"   
    page.theme_mode = ft.ThemeMode.DARK 

    page.update()
    
    # Rola a tela caso o celular do usuário seja muito pequeno verticalmente
    page.scroll = ft.ScrollMode.ADAPTIVE
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 15 # Margem geral para os lados não colarem na tela do celular

    db = GerenciadorDB()

    meu_atleta = Jogador() 
    meu_atleta.id = 1
    meu_atleta.carregar_do_banco(db)
    meu_atleta.dia_atual = 1

    clube_id = meu_atleta.clube_id
    clube_atual = Clube()
    clube_atual.importar_de_dict(db.obter_clube_por_id(clube_id))
    
    
    liga_id = clube_atual.liga_id
    liga_principal = Liga()
    liga_principal.importar_de_dict(db.obter_liga_por_id(liga_id))
    
    liga_principal.gerar_tabela_campeonato()
    tabela_jogos = liga_principal.calendario_confrontos
    
    executando_tempo = [False] 
    dias_corridos_no_play = [0]
    tarefa_ativa = [None]

    # ==========================================
    # VISUAIS TOTALMENTE RESPONSIVOS (SEM WIDTH FIXO)
    # ==========================================
    texto_nome_clube = ft.Text(
        f"👤 {meu_atleta.nome} • {clube_atual.nome}", size=11, weight=ft.FontWeight.BOLD, no_wrap=True
    )
    texto_data_dinheiro = ft.Text(
        f"📅 {meu_atleta.converter_dia_para_mes()} ({meu_atleta.idade} anos) | 💰 R$ {meu_atleta.dinheiro}", 
        size=10, color="grey"
    )
    blokeio_topo_esquerda = ft.Container(content=ft.Column([texto_nome_clube, texto_data_dinheiro], spacing=1), expand=True)
    texto_overall_gigante = ft.Text(f"OVR {meu_atleta.overall}", size=24, weight=ft.FontWeight.W_900, color=ft.Colors.GREEN_400)
    botao_menu = ft.IconButton(icon=ft.Icons.SETTINGS, icon_size=18)
    bloco_direita = ft.Row([texto_overall_gigante, botao_menu], spacing=5, alignment=ft.MainAxisAlignment.END)
    
    # Ocupa 100% da largura disponível do Container pai
    linha_topo = ft.Row([blokeio_topo_esquerda, bloco_direita], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    texto_diario = ft.Text(
        f"• Bem-vindo à {liga_principal.nome}!\n• 20 times prontos. Torneio em Abril.\n• Dê o Play para simular.", size=14
    )
    janela_meio = ft.Container(
        content=texto_diario, height=380, bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST, padding=15, border_radius=10,
    )

    # ==========================================
    # MOTOR DE TEMPO AS SÍNCRONO
    # ==========================================
    async def loop_dos_dias(tabela_jogos, db, clube_atual):
        while executando_tempo[0]:
            meu_atleta.passar_um_dia()
            dias_corridos_no_play[0] += 1 
            
            meu_atleta.salvar_no_banco(db)
            
            texto_data_dinheiro.value = f"📅 {meu_atleta.converter_dia_para_mes()} ({meu_atleta.idade} anos) | 💰 R$ {meu_atleta.dinheiro}"
            texto_nome_clube.value = f"👤 {meu_atleta.nome} • {clube_atual.nome}"
            texto_overall_gigante.value = f"OVR {meu_atleta.overall}"
            
            resultado_do_dia = verificar_evento_do_dia(meu_atleta.dia_atual, tabela_jogos, clube_atual.clube_id, meu_atleta)
            texto_diario.value = f"• {resultado_do_dia}"
            
            velocidade_atual = max(1.0 - (dias_corridos_no_play[0] * 0.05), 0.3)
            page.update()
            
            if meu_atleta.dia_atual in tabela_jogos:
                jogos_da_rodada = tabela_jogos[meu_atleta.dia_atual]
                for casa_id, fora_id in jogos_da_rodada:
                    if casa_id == clube_atual.clube_id or fora_id == clube_atual.clube_id:
                        executando_tempo[0] = False
                        dias_corridos_no_play[0] = 0
                        container_botao_tempo.content = botao_play
                        container_botao_tempo.update()
                        tarefa_ativa[0] = None
                        break
                
            await asyncio.sleep(velocidade_atual)
        tarefa_ativa[0] = None

    def alternar_fluxo_tempo(e):
        if tarefa_ativa[0] is not None and not executando_tempo[0]:
            return
        executando_tempo[0] = not executando_tempo[0]
        if executando_tempo[0]:
            container_botao_tempo.content = botao_pause
            container_botao_tempo.update()
            tarefa_ativa[0] = page.run_task(loop_dos_dias, tabela_jogos, db, clube_atual)
        else:
            dias_corridos_no_play[0] = 0
            container_botao_tempo.content = botao_play
            container_botao_tempo.update()

    def abrir_tela_main(e=None):
        executando_tempo[0] = False  
        container_botao_tempo.content = botao_play
        
        conteudo_principal.content = ft.Column([
            ft.Container(height=10),
            linha_topo,
            ft.Divider(height=20),
            janela_meio,
            ft.Container(height=40),
            barra_navegacao
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        conteudo_principal.update()

    def abrir_tela_carreira(e):
        executando_tempo[0] = False  
        container_botao_tempo.content = botao_play
        conteudo_principal.content = carregar_tela_carreira(meu_atleta, clube_atual, abrir_tela_main)
        conteudo_principal.update()

    # ==========================================
    # CONTROLES DO RODAPÉ (BARRA INFERIOR)
    # ==========================================
    botao_pause = ft.FloatingActionButton(
        icon=ft.Icons.PAUSE, width=60, height=60, bgcolor=ft.Colors.RED_700, on_click=alternar_fluxo_tempo
    )
    botao_play = ft.FloatingActionButton(
        icon=ft.Icons.PLAY_ARROW, width=60, height=60, bgcolor=ft.Colors.GREEN_700, on_click=alternar_fluxo_tempo
    )
    container_botao_tempo = ft.Container(content=botao_play)

    def criar_item_menu(icone, texto, acao_clique=None):
        return ft.Column([
            ft.IconButton(icon=icone, icon_size=24, padding=0, on_click=acao_clique),
            ft.Text(texto, size=10, color="grey", weight=ft.FontWeight.W_500)
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=1)

    aba_carreira = criar_item_menu(ft.Icons.WORK, "Minha Carreira", abrir_tela_carreira)
    aba_time = criar_item_menu(ft.Icons.SPORTS_SOCCER, "Meu time")
    aba_vida = criar_item_menu(ft.Icons.PERSON, "Vida Particular")

    # Modificado para ocupar o espaço de forma limpa
    barra_navegacao = ft.Row([aba_carreira, aba_time, container_botao_tempo, aba_vida], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    # 🌟 A MÁGICA DA RESPONSIVIDADE:
    # Usamos o width fixado no Container base. Como a página está configurada com
    # horizontal_alignment=ft.CrossAxisAlignment.CENTER, no computador ele se mantém centralizado.
    # Em celulares, ele se expande naturalmente preenchendo a tela inteira.
    conteudo_principal = ft.Container(width=380)
    page.add(conteudo_principal)

    abrir_tela_main()

ft.run(main, assets_dir="assets")