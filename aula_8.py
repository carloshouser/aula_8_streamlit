# https://www.youtube.com/watch?v=qRC_GNfz-yk&list=PLYE_6MNsHIyN--yBVaSq9xdNSLO5SNtXY&index=12
#aula_8.pu
# Curso Streamlit Aula 8: Deploy na Nuvem - Seu App Online em Minutos!
# Digamos uma calculadora

# aula_8.py
# pip freeze requirements.txt

import streamlit as st

# Título
st.title('Calculadora Streamlit')

# Campo do primeiro número
num_1 = st.number_input(
    label='Digite o primeiro número',
    format='%0f'
)

# Campo do segundo número
num_2 = st.number_input(
    label='Digite o segundo número',
    format='%0f'
)

colunas = st.columns(4)

# Botão de somas
with colunas[0]:
    if st.button(label='Soma', use_container_width=True):
        resultado = num_1 + num_2
        st.write(f'O resultado é {resultado}')

# Botão de subtração
with colunas[1]:
    if st.button(label='Subtração', use_container_width=True):
        resultado = num_1 - num_2
        st.write(f'O resultado é {resultado}')

# Botão de multiplicação
with colunas[2]:
    if st.button(label='Multiplicação', use_container_width=True):
        resultado = num_1 * num_2
        st.write(f'O resultado é {resultado}')

# Botão de mivisão
with colunas[3]:
    if st.button(label='Divisão', use_container_width=True):
        try:
            resultado = num_1 / num_2
            st.write(f'O resultado é {resultado}')
        except ZeroDivisionError:
            st.error('Não pode dividor por zero!')

            


