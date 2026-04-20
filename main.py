from pyscript import display, document
import numpy as np 
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt

#To remove the font chase message
plt.figure()
plt.plot([0,1], [0, 1])
plt.close()

days_list = []
absence_list = []

def absence_track(event):
    document.getElementById('output').innerHTML = ''
    
    day = document.getElementById('day').value
    absence = int(document.getElementById('absence').value)

    days_list.append(day)
    absence_list.append(absence)

    plt.plot(days_list, absence_list, marker='o')

    plt.title('10 - Sapphire Attendance Checker')
    plt.xlabel('Day')
    plt.ylabel('Absences')

    display(plt, target='output')