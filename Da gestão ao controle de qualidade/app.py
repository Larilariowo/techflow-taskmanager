import streamlit as st
from src.task_manager import TaskManager


# DICIONÁRIO DE ÍCONES SVG 

SVG_LIST_TODO = '<svg xmlns="list-todo.png" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#A78BFA" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="6" height="6" rx="1"/><path d="m3 17 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/></svg>'
SVG_SPROUT = '<svg xmlns="chevron-right.svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#A7F3D0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 20h10"/><path d="M10 20c5.5-2.5 7-7.5 7-14 0 0-4 1-7 5-3-4-7-5-7-5 0 6.5 1.5 11.5 7 14z"/><path d="M12 11c0 3.5-1.5 6.5-2 9"/></svg>'

SVG_CHEVRON_RIGHT = '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'

SVG_CALENDAR = '<svg xmlns="calendar-range.svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F472B6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="M8 2v4"/><path d="M16 2v4"/></svg>'

SVG_WARNING = '<svg xmlns="triangle-alert.svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FBBF24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" x2="12" y1="9" y2="13"/><line x1="12" x2="12.01" y1="17" y2="17"/></svg>'

SVG_ARROW_RIGHT = '<svg xmlns="arrow-right.svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'




# CONFIGURAÇÃO DA PÁGINA WEB

st.set_page_config(
    page_title="TechFlow TaskManager", 
    page_icon="🌸",  
    layout="wide"
)

# Inicializa o gerenciador na sessão do navegador
if "manager" not in st.session_state:
    st.session_state.manager = TaskManager()
    st.session_state.manager.create_task("Configurar Banco de Dados", "Criar schemas iniciais logísticos", "A Fazer", "Alta")
    st.session_state.manager.create_task("Desenvolver Tela de Login", "Criar interface frontend", "A Fazer", "Média")

manager = st.session_state.manager

# ESTILIZAÇÃO 

st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 14px; padding: 10px 0;">
        <div>{SVG_LIST_TODO}</div>
        <h1 style="margin: 0; font-size: 34px; font-weight: 700; color: #F472B6; font-family: 'Segoe UI', sans-serif;">
            TechFlow <span style="color: #A78BFA; font-weight: 300;">TaskManager</span>
        </h1>
    </div>
    """, 
    unsafe_allow_html=True
)
st.markdown("---")


# BARRA LATERAL (Criação de Tarefas)

with st.sidebar:
    st.markdown(
        f"""
        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 15px;">
            {SVG_SPROUT}
            <h3 style="margin: 0; font-size: 20px; color: #A78BFA;">Nova Tarefa</h3>
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    title = st.text_input("Título da Tarefa:")
    desc = st.text_area("Descrição/Detalhes:")
    priority = st.selectbox("Nível de Prioridade:", ["Alta", "Média", "Baixa"])
    status = st.selectbox("Status Inicial:", ["A Fazer", "Em Progresso", "Concluído"])
    
    # Botão de envio customizado com o ícone de seta (->)
    if st.button("Inserir no Sistema"):
        if title:
            manager.create_task(title, desc, status, priority)
            st.success(f"Tarefa '{title}' adicionada com sucesso!")
            st.rerun()
        else:
            st.error("Erro: O título da tarefa é obrigatório.")



# FILTROS DA TELA PRINCIPAL

st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 10px;">
        <span style="vertical-align: middle;">{SVG_CHEVRON_RIGHT}</span>
        <span style="font-weight: 600; font-size: 16px;">Filtro de Operação Logística</span>
    </div>
    """, 
    unsafe_allow_html=True
)
filtro = st.radio("Visualizar por Prioridade:", ["Todas", "Alta", "Média", "Baixa"], horizontal=True)



#  QUADRO KANBAN 

st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 10px; margin-top: 25px; margin-bottom: 20px;">
        {SVG_CALENDAR}
        <h2 style="margin: 0; font-size: 24px; font-weight: 600;">Quadro Kanban de Tarefas</h2>
    </div>
    """, 
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)


todas_tarefas = manager.read_tasks()
if filtro != "Todas":
    todas_tarefas = [t for t in todas_tarefas if t["priority"] == filtro]

# --- COLUNA 1: A FAZER (Rosa Pastel Soft) ---
with col1:
    st.markdown(
        """
        <div style="background-color: #FCE7F3; padding: 12px; border-radius: 10px; text-align: center; margin-bottom: 15px;">
            <b style="color: #DB2777; font-size: 15px;">🌸 A FAZER</b>
        </div>
        """, 
        unsafe_allow_html=True
    )
    for t in todas_tarefas:
        if t["status"] == "A Fazer":
            with st.container(border=True):
                # Se for prioridade Alta, exibe o ícone de Alerta/Warning ao lado
                aviso = f"<span style='float: right;'>{SVG_WARNING}</span>" if t["priority"] == "Alta" else ""
                st.markdown(f"### {t['title']} {aviso}", unsafe_allow_html=True)
                st.write(t["description"])
                st.caption(f"📌 Prioridade: **{t['priority']}**")

# --- COLUNA 2: EM PROGRESSO (Amarelo Pastel Soft) ---
with col2:
    st.markdown(
        """
        <div style="background-color: #FEF3C7; padding: 12px; border-radius: 10px; text-align: center; margin-bottom: 15px;">
            <b style="color: #D97706; font-size: 15px;">⚡ EM PROGRESSO</b>
        </div>
        """, 
        unsafe_allow_html=True
    )
    for t in todas_tarefas:
        if t["status"] == "Em Progresso":
            with st.container(border=True):
                aviso = f"<span style='float: right;'>{SVG_WARNING}</span>" if t["priority"] == "Alta" else ""
                st.markdown(f"### {t['title']} {aviso}", unsafe_allow_html=True)
                st.write(t["description"])
                st.caption(f"📌 Prioridade: **{t['priority']}**")

# --- COLUNA 3: CONCLUÍDO (Verde Menta Soft) ---
with col3:
    st.markdown(
        """
        <div style="background-color: #D1FAE5; padding: 12px; border-radius: 10px; text-align: center; margin-bottom: 15px;">
            <b style="color: #059669; font-size: 15px;"> CONCLUÍDO</b>
        </div>
        """, 
        unsafe_allow_html=True
    )
    for t in todas_tarefas:
        if t["status"] == "Concluído":
            with st.container(border=True):
                st.markdown(f"### {t['title']}", unsafe_allow_html=True)
                st.write(t["description"])
                st.caption(f"✅ Prioridade: **{t['priority']}**")