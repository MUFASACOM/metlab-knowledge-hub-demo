"""Public, read-only demonstration using entirely fictional metallurgical data."""
import streamlit as st

st.set_page_config(page_title='MET-LAB Knowledge Hub | Demo', page_icon='📚', layout='wide')
PROJECTS = [
    {'id':'DEMO-001','title':'Gold Dissolution Demonstration','category':'Hydrometallurgy','status':'Ongoing','owner':'Demo Researcher','objective':'Illustrate how dissolution investigations are recorded and retrieved.','techniques':'XRF, ICP'},
    {'id':'DEMO-002','title':'Coin Blank Surface Investigation','category':'Quality Investigation','status':'Completed','owner':'Demo Analyst','objective':'Illustrate a surface-defect investigation workflow.','techniques':'Optical microscopy, SEM-EDS'},
    {'id':'DEMO-003','title':'Process Water Monitoring Example','category':'Water Analysis','status':'Ongoing','owner':'Demo Technician','objective':'Illustrate how water-monitoring records can be organised.','techniques':'pH, conductivity, ICP'},
]
DOCUMENTS = [
    {'title':'Dissolution Study Outline','type':'Report','project':'DEMO-001','keywords':'dissolution aqua regia','summary':'Fictional report outline with sections for objectives, methods and findings.'},
    {'title':'Hydrometallurgy Reading List','type':'Article','project':'DEMO-001','keywords':'gold hydrometallurgy','summary':'Placeholder references only; no copyrighted papers included.'},
    {'title':'Surface Inspection Procedure Example','type':'Procedure','project':'DEMO-002','keywords':'microscopy SEM-EDS','summary':'Fictional procedure structure, not an approved laboratory SOP.'},
    {'title':'Coin Blank Investigation Summary','type':'Report','project':'DEMO-002','keywords':'coin blank black spots','summary':'Fictional example of an investigation summary. No actual findings are represented.'},
    {'title':'Water Test Results Template','type':'Result','project':'DEMO-003','keywords':'pH conductivity water','summary':'Fictional results template without measurements.'},
]

st.sidebar.title('MET-LAB Knowledge Hub')
st.sidebar.success('PUBLIC DEMONSTRATION')
st.sidebar.caption('All records are fictional. Read-only. No real documents or company data.')
page=st.sidebar.radio('Navigation',['Dashboard','Project Collections','Document Library','About & Next Steps'])

if page=='Dashboard':
    st.title('Metallurgical Laboratory Knowledge Hub')
    st.info('This is a public, read-only demonstration using fictional records.')
    a,b,c,d=st.columns(4)
    a.metric('Example Projects',len(PROJECTS))
    b.metric('Example Documents',len(DOCUMENTS))
    c.metric('Ongoing',sum(p['status']=='Ongoing' for p in PROJECTS))
    d.metric('Completed',sum(p['status']=='Completed' for p in PROJECTS))
    st.subheader('Project Categories')
    st.bar_chart({'Projects':{p['category']:sum(x['category']==p['category'] for x in PROJECTS) for p in PROJECTS}})
    st.subheader('Example Project Register')
    st.dataframe([{'Project ID':p['id'],'Title':p['title'],'Category':p['category'],'Status':p['status']} for p in PROJECTS],hide_index=True,use_container_width=True)
elif page=='Project Collections':
    st.title('Project Collections')
    selected=st.selectbox('Choose a project',[p['id']+' | '+p['title'] for p in PROJECTS])
    project=next(p for p in PROJECTS if selected.startswith(p['id']))
    st.subheader(project['title'])
    st.write('**Objective:**',project['objective'])
    st.write('**Category:**',project['category'])
    st.write('**Status:**',project['status'])
    st.write('**Responsible:**',project['owner'])
    st.write('**Analytical techniques:**',project['techniques'])
    st.subheader('Related Documents')
    for d in DOCUMENTS:
        if d['project']==project['id']:
            with st.expander(d['title']+' ('+d['type']+')'):
                st.write(d['summary'])
                st.caption('Demo record only. No file attached.')
elif page=='Document Library':
    st.title('Document Library')
    q=st.text_input('Search title, keywords, or summary')
    category=st.selectbox('Document type',['All','Report','Article','Procedure','Result'])
    found=[d for d in DOCUMENTS if (category=='All' or d['type']==category) and q.casefold() in ' '.join([d['title'],d['keywords'],d['summary']]).casefold()]
    st.write(f'{len(found)} example document(s) found')
    for d in found:
        with st.expander(d['title']+' | '+d['type']):
            st.write('Project:',d['project'])
            st.write('Description:',d['summary'])
            st.caption('Read-only demonstration. Upload/download requires the approved private version.')
else:
    st.title('About This Demonstration')
    st.write('This prototype demonstrates navigation, project collections, document categories, search and dashboard reporting.')
    st.warning('No authentication, upload, deletion or confidential records are enabled in this public demo.')
    st.write('For departmental use: IT-approved hosting, Microsoft Entra ID sign-in, shared database, durable document storage, backups and audit controls are required.')
