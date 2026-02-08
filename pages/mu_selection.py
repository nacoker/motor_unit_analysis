# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 15:06:14 2026

@author: nickwork
"""

from preprocessing import return_mu_list

import streamlit as st

if ('firings' or 'stats') not in st.session_state:
    st.warning('Please upload a firings file before proceeding to this step.')
    st.stop()
    
else:
    firings = st.session_state['firings']
    mu_list = return_mu_list(firings)
    stats = st.session_state['stats']
    stats['MU_number'] = mu_list
    
st.subheader("Step 2: Select the Motor Units You'd like to visualize")
accuracy_limit = st.slider('What accuracy limit would you like to use for motor unit analysis?',
                           min_value = 0,
                           max_value = 100,
                           value = 90,
                           step = 1)

mus_filtered = stats.loc[stats['Accuracy'] >= accuracy_limit,
                         ['MU_number','Accuracy']]

st.dataframe(mus_filtered)

mu_selection = st.multiselect('Which Motor Units would you like to further inspect?',
                            options = mus_filtered['MU_number'])

show_mus = st.button('Proceed to Step 3.')

if show_mus:
    st.session_state['mu_selection'] = mu_selection
    
    st.switch_page('show_mus.py')