import streamlit as st

st.sidebar.title('Hospital Gael Oliveira')

st.title('Cáculo do IMC')

altura= st.text_input('digite sua altura: ')
peso= st.text_input('digite seu peso: ')

if st.button('calcular'):
    peso = float(peso)
    altura = float(altura)
    imc= peso /(altura**2 )
    if imc <= 18.5:
        st.warning(f'o seu IMC e:{imc} esta abaixo do peso ')
        st.warning('E necessario comer mais')
    elif imc<=24.9:  
        st.warning(f'o seu IMC e:{imc} o peso esta nomal')
        st.warning('peso esta otimo')
    elif imc<=29.9:
        st.warning(f'o seu IMC e:{imc} esta com sobrepeso')
        st.warning('necessario fazer uma dieta e treinar')
    elif imc<=34.9:
        st.warning(f'o seu IMC e:{imc} obesidade grau 1 ')
        st.warning('necessario fazer uma dieta,treinar e preciso de um medico especialista no assunto')
    elif imc<=39.9:
        st.warning(f'o seu IMC e:{imc} obesidade grau 2')
        st.warning('necessario fazer uma dieta rigida,treinar e preciso de um medico especialista no assunto')
    else:
        st.warning(f'{imc} esta com obesidade grau 3')
        st.warning('necessario fazer uma dieta rigida,treinar e preciso de um medico especialista no assunto')