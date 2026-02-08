# Motor Unit Analysis Tool

This project is a streamlit app that uses .txt files from a Delsys Neuromap decomposition process and visualizes user-selected motor units.

The app consists of three steps: data importing, motor unit selection, and visualization.

## Step 1: Data import

When decomposing EMG files using Neuromap, users are given the option to export results, which gives four files. 

- **Firings:** This file consists of the timing information for all firings associated with identified motor units. Values are reported in seconds.
- **MFRs:** This file consists of mean firing rates for all identified motor units across samples. Each motor unit will have a designated column, and all rows represent the average over a given time window throughout the recording period.
- **MUAPs:** This file contains a 4-channel representation of the action potential waveform for all available motor units.
- **Stats:** This file contains tabular data of summary statistics, both for the overall recording period as well as any specified time windows. Stats provided include decomposition accuracy, interpulse interval, mean firing rate, action potential amplitude, and others.

For this app, you will need the `firings.txt`,`muaps.txt`, and `stats.txt` files. 

Start by uploading them into the file uploader boxes provided.

## Step 2: Motor Unit Selection

The goal here is to drill down a bit more and select motor units you are actually interested in analyzing. By default, the Neuromap output will provide all identified motor units, including those decomposed with low accuracy. A slider is provided that will allow you to set your own accuracy limit, and motor units below the accuracy threshold will be removed. 

After setting your accuracy limit, a table of motor units and their accuracy values are provided. You can then select as many motor units as you would like to proceed to step 3. 

## Step 3: Motor Unit Visualization

In step 3, a dropdown will allow you to select an individual motor unit and use the `muaps` file to visualize all four channels of the action potential waveform. 

## Planned Updates

1. Calculating action potential amplitude in each channel and providing that value as a metric below the visualization.
2. Adding the motor unit decomposition accuracy to the plot. 
3. Adding an option for visualizing multiple motor units at the same time.
4. Creating functions for pulling action potential waveforms from the raw EMG signal using spike-triggered averaging and overlaying those waveforms on top of the decomposed waveforms.