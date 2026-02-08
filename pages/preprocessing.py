# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 14:12:01 2026

@author: nickwork
"""

import pandas as pd
import re

def import_file(filename):
    return pd.read_csv(filename, sep='\t')

def return_mu_list(firings):
    #Function returns the list of all identified MUs to feed into dropdowns
    return firings.columns.str.split('_').str[0]

def return_mu_dict(mu_list):
    # Function returns mu_list as a dictionary of key-value pairs to clean up
    # dropdowns in step 3.
    result = {}
    for entries in mu_list:
        prefix, number = re.match(r"([A-Za-z]+)(\d+)", entries).groups()
        result[entries] = int(number)
        
    return result