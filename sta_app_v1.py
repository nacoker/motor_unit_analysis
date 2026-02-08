# -*- coding: utf-8 -*-
"""
Created on Thu Sep 29 12:35:56 2022

@author: ncoker
"""

'''
This is basically everything I'm looking for in the app. However, it seems like the cross-correlation outputs are very low, 
much lower than you'd expect. Need to look into this more and see if there's a solution. 
'''

import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib import cm
from scipy import signal

header = st.container()
timing_import = st.container()
emg_import = st.container()
muap_generation = st.container()
muap_import = st.container()
results = st.container()

with header:
    st.header('Welcome to Spike-triggered Averaging Analysis!')
    st.text('To get started, upload your Delsys motor unit files below')
    
with timing_import:
    with st.expander('Step 1: Upload your "Firings" motor unit file'):
        firings_filename = st.file_uploader('Upload your firings here:')
        def discharge_timing_import(firings_filename):
            data = pd.read_csv(firings_filename,sep='\t')
            return data
        def discharge_wave(data,column):
            waveforms = data[[column]]
            waveforms['start_interval'] = waveforms.loc[:,column] - 0.01
            waveforms['end_interval'] = waveforms.loc[:,column] + 0.01
            waveforms.set_axis(['timings','start_interval','end_interval'],axis=1,inplace=True)
            return waveforms
        timings = discharge_timing_import(firings_filename)
        column = st.selectbox('Which MU would you like to analyze?',timings.columns)
        try:
            waveforms = discharge_wave(timings,column)
        except:
            pass
        st.write(waveforms)
        
with emg_import:
    with st.expander('Step 2: Upload your sEMG file'):
        emg_filename = st.file_uploader('Upload your EMG file here:')
        def emg_file_import(emg_filename):
            '''
            Parameters
            ----------
            path : string
            full file path which should be the relevant output from import_list.
            
            Returns
            -------
            data : DataFrame
            Dataframe of force-time curve values during submaximal ramp contraction.
            
            '''
            data = pd.read_csv(emg_filename,sep='\t',usecols=[0,1,3,5,7],names=['time','emg_ch1','emg_ch2','emg_ch3','emg_ch4'],header=0)
            return data
        try:
            emg = emg_file_import(emg_filename)
        except:
            pass
        fig,ax = plt.subplots(2,2)
        ax[0,0].plot(emg['time'],emg['emg_ch1'],label='ch_1')
        ax[0,0].legend(loc='upper right')
        ax[0,1].plot(emg['time'],emg['emg_ch2'],label='ch_2')
        ax[0,1].legend(loc='upper right')
        ax[1,0].plot(emg['time'],emg['emg_ch3'],label='ch_3')
        ax[1,0].legend(loc='upper right')
        ax[1,1].plot(emg['time'],emg['emg_ch4'],label='ch_4')
        ax[1,1].legend(loc='upper right')
        fig.supxlabel('Time (s)')
        fig.supylabel('EMG (uV RMS)')
        st.pyplot(fig)
        
with muap_generation:
    with st.expander('Step 3: Generate MUAP trains from discharges:'):
        start_time = st.number_input('Enter the start time for waveform averaging:',value = 14.98)
        end_time = st.number_input('Enter the stop time for waveform averaging:',value = 18.02)
        channels = emg[['emg_ch1','emg_ch2','emg_ch3','emg_ch4']]
        n_channels = len(channels)
        def spike_triggered_average(timings,data,channels,start_time,end_time):
            start = timings.timings.searchsorted(start_time,side='right')
            end = timings.timings.searchsorted(end_time,side='left')
            timings2 = timings.loc[start:end,:].reset_index()
            columns = len(timings2)
            rows = 45
            muaps = np.empty((n_channels,columns,rows))
            #muaps = {key: [] for key in range(len(timings2))}
            for i in range(len(timings2)):
                discharge_start = timings2.loc[i,'start_interval']
                discharge_end = timings2.loc[i,'end_interval']
                discharge_ch1 = emg.loc[emg['time'].between(discharge_start,discharge_end),'emg_ch1']
                discharge_ch2 = emg.loc[emg['time'].between(discharge_start,discharge_end),'emg_ch2']
                discharge_ch3 = emg.loc[emg['time'].between(discharge_start,discharge_end),'emg_ch3']
                discharge_ch4 = emg.loc[emg['time'].between(discharge_start,discharge_end),'emg_ch4']
                muaps[0,i] = discharge_ch1
                muaps[1,i] = discharge_ch2
                muaps[2,i] = discharge_ch3
                muaps[3,i] = discharge_ch4
            ch1_waveform = pd.Series(muaps[0].mean(axis=0))
            ch2_waveform = pd.Series(muaps[1].mean(axis=0))
            ch3_waveform = pd.Series(muaps[2].mean(axis=0))
            ch4_waveform = pd.Series(muaps[3].mean(axis=0))
            muap_shape = pd.concat([ch1_waveform,ch2_waveform,ch3_waveform,ch4_waveform],axis=1)
            return muap_shape
        muap_shape = spike_triggered_average(waveforms,emg,channels,start_time=start_time,end_time = end_time)
        fig2,ax2 = plt.subplots(2,2)
        ax2[0,0].plot(muap_shape.loc[:,0],color = 'blue',label = 'ch1')
        ax2[0,1].plot(muap_shape.loc[:,1], color = 'red', label = 'ch2')
        ax2[1,0].plot(muap_shape.loc[:,2], color = 'green', label = 'ch3')
        ax2[1,1].plot(muap_shape.loc[:,3], color = 'orange', label = 'ch4')
        fig2.legend()
        st.pyplot(fig2)

with muap_import:
    with st.expander('Step 4: Upload your "MUAPs" motor unit file:'):
        muaps_filename = st.file_uploader('Upload your MUAPs file here:')
        def muaps_import(muaps_filename):
            muap_data = pd.read_csv(muaps_filename,sep='\t',names=['MU_Num','ch1','ch2','ch3','ch4'],header=0)
            return muap_data
        try:
            muap_data = muaps_import(muaps_filename)
        except:
            pass
        motor_units = muap_data['MU_Num'].unique()
        n_motor_units = len(motor_units)
        channels = muap_data[['ch1','ch2','ch3','ch4']]
        waveform_length = 111 #Delsys defaults to 111 samples of data per MU waveform
        delsys_mu = st.selectbox('Which MU would you like to analyze?',motor_units)
        delsys_waveform = muap_data[muap_data['MU_Num'] == delsys_mu].reset_index(drop=True)
        sample_start = 30
        sample_end = 75
        delsys_waveform = delsys_waveform.iloc[sample_start:sample_end,:].reset_index()
        fig3,ax3 = plt.subplots(2,2)
        ax3[0,0].plot(delsys_waveform.iloc[:,2],color = 'blue',label = 'ch1')
        ax3[0,1].plot(delsys_waveform.iloc[:,3], color = 'red', label = 'ch2')
        ax3[1,0].plot(delsys_waveform.iloc[:,4], color = 'green', label = 'ch3')
        ax3[1,1].plot(delsys_waveform.iloc[:,5], color = 'orange', label = 'ch4')
        fig3.legend()
        st.pyplot(fig3)
        st.write(delsys_waveform)
        
with results:
    with st.expander('Step 4: View your results:'):        
        fig4,ax4 = plt.subplots(2,2)
        ax4[0,0].plot(muap_shape.loc[:,0],color = 'blue',label = 'STA')
        ax4[0,0].plot(delsys_waveform.iloc[:,2],color = 'blue',label = 'Delsys')
        ax4[0,1].plot(muap_shape.loc[:,1], color = 'red', label = 'STA')
        ax4[0,1].plot(delsys_waveform.iloc[:,3], color = 'red', label = 'Delsys')
        ax4[1,0].plot(muap_shape.loc[:,2], color = 'green', label = 'STA')
        ax4[1,0].plot(delsys_waveform.iloc[:,4], color = 'green', label = 'Delsys')
        ax4[1,1].plot(muap_shape.loc[:,3], color = 'orange', label = 'STA')
        ax4[1,1].plot(delsys_waveform.iloc[:,5], color = 'orange', label = 'Delsys')
        st.pyplot(fig4)
        ch1_xcorr = signal.correlate(muap_shape.iloc[:,0],delsys_waveform.iloc[:,2])
        ch2_xcorr = signal.correlate(muap_shape.iloc[:,1],delsys_waveform.iloc[:,3])
        ch3_xcorr = signal.correlate(muap_shape.iloc[:,2],delsys_waveform.iloc[:,4])
        ch4_xcorr = signal.correlate(muap_shape.iloc[:,3],delsys_waveform.iloc[:,5])
        st.write("The maximal cross-correlation in channel 1 is:",ch1_xcorr.max())
        st.write("The maximal cross-correlation in channel 2 is:",ch2_xcorr.max())
        st.write("The maximal cross-correlation in channel 3 is:",ch3_xcorr.max())
        st.write("The maximal cross-correlation in channel 4 is:",ch4_xcorr.max())