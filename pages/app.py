# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 15:00:33 2026

@author: nickwork
"""

import streamlit as st

upload = st.Page('upload.py',
                 title = 'Step 1: Import Your Data')
mu_selection = st.Page('mu_selection.py',
                       title = 'Step 2: Selet the Motor Units You Want to Process')
show_mus = st.Page('show_mus.py',
                   title = "Step 3: See the Motor Unit Action Potentials You've Selected.")


pg = st.navigation([upload, mu_selection, show_mus])

pg.run()