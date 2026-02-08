# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 14:30:52 2026

@author: nickwork
"""

import streamlit as st
import pandas as pd

from preprocessing import import_file

st.header('Import Your Files Here:')
fileSource = st.radio('Would you like to use sample files, or upload your own?',
                      options = ['Sample files',
                                 'I have my own files'],
                      index = 1)
if fileSource == 'I have my own files':
    firings_filename = st.file_uploader('Upload your firings file here:')
    muaps_filename = st.file_uploader('Upload your file of MUAP shapes here:')
    stats_filename = st.file_uploader('Upload your file of MU stats here:')
    
readFiles = st.button('Proceed to Step 2.')
    
if readFiles:
    match fileSource:
        case 'Sample files':
            firings = import_file('pilot_data/trial1_fiftyPercent/firings.txt')
            muaps = import_file('pilot_data/trial1_fiftyPercent/muaps.txt')
            stats = import_file('/pilot_data/trial1_fiftyPercent/stats.txt')
        case 'I have my own files':
            firings = import_file(firings_filename)
            muaps = import_file(muaps_filename)
            stats = import_file(stats_filename)
        
    st.session_state['firings'] = firings
    st.session_state['muaps'] = muaps
    st.session_state['stats'] = stats
    
    st.switch_page('mu_selection.py')