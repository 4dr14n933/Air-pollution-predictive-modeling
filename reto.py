import numpy as np
import matplotlib.pyplot as plt
import json
  
# abrir JSON 
f = open('contaminantes_2022.json')
# crear
datos_2022 = json.load(f)
# cierra JSON
f.close()

# arreglo de horas para un año no-biciesto
Nhoras = 365*24 
t = np.arange(0,Nhoras)

# selecciono dos ubicaciones y dos contaminantes
locs = ['MGH','CCA','ATI']; Nlocs = len(locs)
conts = ['NOX', 'O3']; Nconts = len(conts)

# precreo una tabla vacía
data = np.empty((Nhoras,Nlocs,Nconts)); data.fill(np.NaN)
#['pollutionMeasurements']['date']['2022-01-01 01:00']['CO']['AJM']

#%% Voy a extraer los datos de dos contaminantes en dos ubicaciones
for ii,i in enumerate(conts):
 for jj,j in enumerate(locs): 
  for kk,k in enumerate(datos_2022['pollutionMeasurements']['date'].keys()):   
   aux = datos_2022['pollutionMeasurements']['date'][k][i][j]
   if len(aux)>0:
    data[kk,jj,ii] = float(aux)
  del k,kk  
 del j,jj  
del i,ii    

 

# Gráficas
yls = [[0,400],[0,200]]
fsize = 16
plt.figure() 
for j in range(Nlocs):
 for k in range(Nconts):   
  plt.subplot(2,3,k*Nlocs+j+1)   
  if k==1:
   plt.axhline(150,linewidth=2,color='grey')    
  plt.scatter(t,data[:,j,k],s=8,c='k')    
  plt.ylabel(conts[k],fontsize=fsize-1)
  plt.xlabel('tiempo',fontsize=fsize-2)
  plt.title(locs[j],fontsize=fsize-1)
  plt.ylim(yls[k])
 del k 
del j 
plt.tick_params(labelsize=fsize-3)
plt.suptitle('Concentraciones para 2 contaminantes en 2 ubicaciones en 2022',fontsize=fsize)

#%%
### Diagramas de dispersión contemporáneos entre variables
th1 = 150
th2 = 125
ind_g1 = data[:,1,1] >= th1 
ind_12 = np.logical_and(data[:,1,1]>=th2, data[:,1,1]<th1)
ind_l2 = data[:,1,1] < th2

cols = ['r','m','b'];
labs = ['cont','pre','no']
inds = [[1,0],[0,1]] # [loc,cont]
plt.figure()
for j in range(2):
 plt.subplot(1,2,j+1)
 plt.axhline(th1,linewidth=2,color='grey')   
 for k in range(3):
  if k==0:
   aux = ind_g1  
  if k==1:
   aux = ind_12  
  if k==2:
   aux = ind_l2  
  plt.scatter(data[aux,inds[j][0],inds[j][1]],data[aux,1,1],c=cols[k],s=20,label=labs[k])
 del k
 plt.xlabel(conts[inds[j][1]]+' en '+locs[inds[j][0]],fontsize=fsize-1)
 plt.ylabel('O3 en CCA',fontsize=fsize-2)
 plt.tick_params(labelsize=fsize-3)
 plt.legend(fontsize=fsize-3)
del j
plt.suptitle('relaciones contemporáneas entre variables',fontsize=16)


#%% Diagramas de dispersión con time lags
lags = np.arange(1,10,1)
plt.figure()
for j in lags:
 plt.subplot(3,3,j)   
 plt.axhline(150,linewidth=2,color='grey')    
 plt.axvline(150,linewidth=2,color='grey')    
 plt.scatter(data[:-j,1,1],data[j:,1,1],c='k',s=10,marker='.')
 plt.tick_params(labelsize=fsize-3)
 plt.xlabel('O3 en CCA, válido en t-'+str(j),fontsize=fsize-2)
 plt.ylabel('O3 en CCA, válido en t',fontsize=fsize-2)
 plt.xlim([0,180]);  plt.ylim([0,180])
del j
plt.suptitle('relaciones desfazadas en el tiempo \n O3 en CCA en diferentes tiempos',fontsize=16)
plt.subplots_adjust(top=0.915,bottom=0.08,left=0.1,right=0.905,hspace=0.29,wspace=0.265)