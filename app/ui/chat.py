import streamlit as st
from app.agent.assistant import HardwareAssistant
from app.agent.registry import ToolRegistry

st.set_page_config(page_title='Local Hardware Q&A',page_icon='💻',layout='wide')
st.markdown('''<style>.block-container{max-width:1100px;padding-top:2rem}.hero{padding:22px;border-radius:16px;background:linear-gradient(120deg,#172554,#155e75);color:white} [data-testid="stChatMessage"]{border-radius:14px}</style>''',unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>💻 Local Hardware Q&A Assistant</h1><p>Ask questions about your Linux laptop using live, read-only inspection.</p></div>',unsafe_allow_html=True)
if 'assistant' not in st.session_state: st.session_state.assistant=HardwareAssistant()
if 'messages' not in st.session_state: st.session_state.messages=[]
with st.sidebar:
    st.success('Local-first mode')
    st.caption('No cloud API is configured. Optional Ollama runs locally.')
    if st.button('Clear conversation'): st.session_state.messages=[]; st.session_state.assistant=HardwareAssistant(); st.rerun()
st.subheader('Hardware overview')
reg=ToolRegistry(); cols=st.columns(4)
for c,(label,name,key) in zip(cols,[('CPU','get_cpu_info','cpu_model'),('RAM','get_memory_info','total_ram_gb'),('Storage','get_storage_info','devices'),('GPU','get_gpu_info','gpus')]):
    try:
        d=reg.execute(name,{})
        val=d.get(key)
        if name=='get_memory_info': val=f"{val} GB" if val is not None else 'Unavailable'
        elif name=='get_storage_info': val=f"{len(val)} disk(s)"
        elif name=='get_gpu_info': val=f"{len(val)} device(s)"
        c.metric(label,str(val or 'Unavailable'))
    except Exception: c.metric(label,'Unavailable')
st.divider(); st.subheader('Chat')
for m in st.session_state.messages:
    with st.chat_message(m['role']): st.markdown(m['content'])
q=st.chat_input('Ask about RAM, CPU, storage, GPU, or Linux...')
if q:
    st.session_state.messages.append({'role':'user','content':q})
    with st.chat_message('user'): st.markdown(q)
    with st.chat_message('assistant'):
        with st.spinner('Inspecting hardware with allow-listed tools...'): result=st.session_state.assistant.ask(q)
        st.markdown(result['answer']); st.caption('Tools used: '+', '.join(result['tools']))
    st.session_state.messages.append({'role':'assistant','content':result['answer']})
