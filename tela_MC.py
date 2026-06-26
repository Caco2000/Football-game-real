# tela_MC.py
import flet as ft
import threading

def carregar_tela_carreira(atleta, clube, ao_voltar_main):
    tela_atual = "menu_principal"
    area_botoes_dinamica = ft.Container()

    def gerenciar_voltar(e):
        nonlocal tela_atual
        if tela_atual == "selecionando_tipo_treino":
            tela_atual = "submenu_treino"
            desenhar_botoes()
        elif tela_atual == "submenu_treino":
            tela_atual = "menu_principal"
            desenhar_botoes()
        else:
            ao_voltar_main(e)

    botao_voltar = ft.IconButton(
        icon=ft.Icons.ARROW_BACK_IOS_NEW, 
        icon_size=18, 
        on_click=gerenciar_voltar 
    )
    titulo_tela = ft.Text("MINHA CARREIRA", size=14, weight=ft.FontWeight.BOLD, color="grey")
    botao_menu_fake = ft.IconButton(icon=ft.Icons.SETTINGS, icon_size=18, disabled=True, icon_color="transparent")
    
    # Tirado width estático
    linha_topo_mc = ft.Row(
        [botao_voltar, titulo_tela, botao_menu_fake], 
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

    def aplicar_efeitos_comuns(container):
        def tratar_hover(e):
            try:
                e.control.bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH if e.data == "true" else ft.Colors.SURFACE_CONTAINER_HIGHEST
                e.control.update()
            except:
                pass

        def tratar_clique(e):
            try:
                e.control.scale = 1.04
                e.control.update()
            except:
                pass

            def resetar_escala(event):
                try:
                    if event.control and event.control.page:
                        event.control.scale = 1.0
                        event.control.update()
                except:
                    pass

            threading.Timer(0.08, resetar_escala, [e]).start()

        container.on_hover = tratar_hover
        container.on_click = tratar_clique

    # Card adaptável
    card_dados = ft.Container(
        height=55, 
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        border_radius=12,
        padding=ft.Padding(left=15, top=12, right=15, bottom=12),
        animate_scale=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
        animate_size=ft.Animation(300, ft.AnimationCurve.EASE_IN_OUT), 
    )

    def alternar_caixa_dados(e):
        if card_dados.height == 55:
            card_dados.height = 260
            card_dados.content = ft.Row([
                ft.Column([
                    ft.Row([
                        ft.Icon(ft.Icons.BADGE, color=ft.Colors.GREEN_400, size=20),
                        ft.Text("FICHA DO ATLETA", size=12, weight=ft.FontWeight.BOLD, color="grey")
                    ], spacing=5),
                    ft.Text(f"Nome: {atleta.nome}", size=12, weight=ft.FontWeight.W_500),
                    ft.Text(f"Idade: {atleta.idade} anos", size=12, weight=ft.FontWeight.W_500),
                    ft.Text(f"Clube: {clube.nome}", size=12, weight=ft.FontWeight.W_500, no_wrap=True),
                    ft.Text(f"Posição: {atleta.posicao}", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_400),
                    ft.Text(f"⚽ Gols: {atleta.gols_temporada} | 🎯 Assist: {atleta.assistencias_temporada}", size=11, color="grey"),
                    ft.Container(height=5),
                    ft.Container(
                        content=ft.Text(f"{atleta.overall}", size=24, weight=ft.FontWeight.W_900, color=ft.Colors.SURFACE),
                        bgcolor=ft.Colors.GREEN_400,
                        padding=ft.Padding(12, 4, 12, 4),
                        border_radius=6,
                        alignment=ft.Alignment(0, 0)
                    )
                ], alignment=ft.MainAxisAlignment.START, horizontal_alignment=ft.CrossAxisAlignment.START, width=150, spacing=4),
                
                ft.VerticalDivider(width=1, color=ft.Colors.OUTLINE_VARIANT),
                
                ft.Container(
                    content=ft.ListView([
                        ft.Text(f"🔥 At. Ofensiva: {atleta.atencao_ofensiva}", size=11),
                        ft.Text(f"🎯 Finalização: {atleta.finalizacao}", size=11),
                        ft.Text(f"⚡ Velocidade: {atleta.velocidade}", size=11),
                        ft.Text(f"⚽ Drible: {atleta.drible}", size=11),
                        ft.Text(f"👟 Pas. Rasteiro: {atleta.passe_rasteiro}", size=11),
                        ft.Text(f"💪 Resistência: {atleta.resistencia}", size=11),
                        ft.Text(f"🛡️ Desarme: {atleta.desarme}", size=11),
                        ft.Text(f"🦘 Saltar: {atleta.saltar}", size=11),
                    ], spacing=6),
                    expand=True,
                    height=230
                )
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.START)
        else:
            card_dados.height = 55
            card_dados.content = ft.Row([
                ft.Icon(ft.Icons.PERSON_SEARCH, size=24, color=ft.Colors.GREEN_400),
                ft.VerticalDivider(width=10, color="transparent"),
                ft.Text("Dados do Atleta", size=13, weight=ft.FontWeight.W_600),
                ft.Row([ft.Text("Clique para abrir", size=11, color="grey"), ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=16, color="grey")], spacing=2)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        card_dados.update()

    card_dados.content = ft.Row([
        ft.Icon(ft.Icons.PERSON_SEARCH, size=24, color=ft.Colors.GREEN_400),
        ft.VerticalDivider(width=10, color="transparent"),
        ft.Text("Dados do Atleta", size=13, weight=ft.FontWeight.W_600),
        ft.Row([ft.Text("Clique para abrir", size=11, color="grey"), ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=16, color="grey")], spacing=2)
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    
    aplicar_efeitos_comuns(card_dados)
    original_click = card_dados.on_click
    def click_combinado(e):
        original_click(e)
        alternar_caixa_dados(e)
    card_dados.on_click = click_combinado

    def criar_botao_menu(icone_nome, texto_principal, subtexto=None, acao_clique=None):
        conteudo_botao = ft.Row([
            ft.Icon(icone_nome, size=24, color=ft.Colors.GREEN_400),
            ft.VerticalDivider(width=10, color="transparent"),
            ft.Column([
                ft.Text(texto_principal, size=13, weight=ft.FontWeight.W_600),
                *([ft.Text(subtexto, size=10, color="grey")] if subtexto else [])
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=1)
        ], alignment=ft.MainAxisAlignment.START)

        btn = ft.Container(
            content=conteudo_botao,
            height=55,
            bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
            border_radius=10,
            padding=ft.Padding(left=15, top=0, right=15, bottom=0),
            animate_scale=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
        )
        aplicar_efeitos_comuns(btn)
        
        if acao_clique:
            click_original = btn.on_click
            def clique_customizado(e):
                if click_original:
                    click_original(e)
                acao_clique(e)
            btn.on_click = clique_customizado
            
        return btn

    def ir_para_treino(e):
        nonlocal tela_atual
        tela_atual = "submenu_treino"
        desenhar_botoes()

    def abrir_selecao_treino(e):
        nonlocal tela_atual
        tela_atual = "selecionando_tipo_treino"
        desenhar_botoes()

    def confirmar_estilo_treino(e, dropdown_controle):
        nonlocal tela_atual
        if dropdown_controle.value:
            atleta.tipo_treino = dropdown_controle.value
        tela_atual = "submenu_treino"
        desenhar_botoes()

    def desenhar_botoes():
        if tela_atual == "menu_principal":
            area_botoes_dinamica.content = ft.Column([
                criar_botao_menu(ft.Icons.SPORTS, "Treinamento Diário", acao_clique=ir_para_treino),
                criar_botao_menu(ft.Icons.BUSINESS_CENTER, "Negociar Contrato"),
                criar_botao_menu(ft.Icons.ANALYTICS, "Estatísticas da Temporada"),
            ], spacing=12)
        
        elif tela_atual == "submenu_treino":
            area_botoes_dinamica.content = ft.Column([
                criar_botao_menu(
                    icone_nome=ft.Icons.FITNESS_CENTER, 
                    texto_principal="Tipo de Treino", 
                    subtexto=f"Foco: {atleta.tipo_treino}", 
                    acao_clique=abrir_selecao_treino
                ),
            ], spacing=12)
            
        elif tela_atual == "selecionando_tipo_treino":
            dd_estilos = ft.Dropdown(
                label="Selecione seu Estilo de Jogo",
                value=atleta.tipo_treino,
                text_size=12,
                options=[
                    ft.dropdown.Option("Equilibrado"),
                    ft.dropdown.Option("Artilheiro (Fox in the Box)"),
                    ft.dropdown.Option("Falso 9"),
                    ft.dropdown.Option("Segundo Atacante (Creative Playmaker)"),
                    ft.dropdown.Option("Orquestrador (Orchestrator)"),
                    ft.dropdown.Option("Segundo Volante (Box-to-Box)"),
                    ft.dropdown.Option("Destruidor (Destroyer)"),
                    ft.dropdown.Option("Especialista em Cruzamento (Cross Specialist)"),
                    ft.dropdown.Option("Ponta de Lança (Hole Player)"),
                    ft.dropdown.Option("Clássico Nº 10 (Classic Nº 10)"),
                    ft.dropdown.Option("Zagueiro Ofensivo (Extra Frontman)"),
                    ft.dropdown.Option("Defensor Criativo (Build Up)"),
                    ft.dropdown.Option("Lateral Ofensivo (Full-back Finisher)"),
                    ft.dropdown.Option("Especialista em Sobreposição (Overlapping Run)"),
                    ft.dropdown.Option("Goleiro Ofensivo (Offensive Goalkeeper)"),
                    ft.dropdown.Option("Goleiro Defensivo (Defensive Goalkeeper)"),
                ],
            )
            
            area_botoes_dinamica.content = ft.Container(
                content=ft.Column([
                    ft.Text("⚙️ DIRETRIZES TÁTICAS", size=12, weight=ft.FontWeight.BOLD, color="grey"),
                    dd_estilos,
                    ft.ElevatedButton(
                        content=ft.Text("Confirmar Novo Foco", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                        bgcolor=ft.Colors.GREEN_700,
                        height=42,
                        on_click=lambda e: confirmar_estilo_treino(e, dd_estilos)
                    )
                ], spacing=10),
                bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                padding=15,
                border_radius=12
            )
        
        try:
            area_botoes_dinamica.update()
        except:
            pass

    desenhar_botoes()

    return ft.Column([
        ft.Container(height=10),
        linha_topo_mc,
        ft.Divider(height=15, color="transparent"),
        card_dados,                     
        ft.Container(height=15),        
        area_botoes_dinamica              
    ])