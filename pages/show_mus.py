# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 15:31:33 2026

@author: nickwork
"""

from preprocessing import return_mu_dict

import streamlit as st
import matplotlib.pyplot as plt

if 'mu_selection' not in st.session_state:
    st.error('Select Motor Units for analysis in Step 2 first.')
    st.stop()
    
else:
    mu_selection = st.session_state['mu_selection']
    muaps = st.session_state['muaps']
    
mu_dict = return_mu_dict(mu_selection)

mu_list = st.selectbox('Which Motor Unit Waveform would you like to visualize?',
                       options = mu_dict.values())
    
muap = muaps.loc[muaps['MU_Num'] == mu_list]

fig,ax = plt.subplots(2, 2, sharex = True, sharey = True)
fig.supxlabel('Index')
fig.supylabel('Membrane Potential (V)')
ax[0,0].set_title('Ch1_MUAP')
ax[0,0].plot(muap.index,muap['Ch1_MUAP_mV.txt'])
ax[0,1].set_title('Ch2_MUAP')
ax[0,1].plot(muap.index,muap['Ch2_MUAP_mV.txt'])
ax[1,0].set_title('Ch3_MUAP')
ax[1,0].plot(muap.index,muap['Ch3_MUAP_mV.txt'])
ax[1,1].set_title('Ch4_MUAP')
ax[1,1].plot(muap.index,muap['Ch4_MUAP_mV.txt'])

st.pyplot(fig)