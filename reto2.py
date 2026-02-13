import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import json

# Function to correct the invalid time format
def correct_time_format(date_str):
    if "24:00" in date_str:
        corrected_date = pd.to_datetime(date_str.replace("24:00", "00:00")) + pd.Timedelta(days=1)
        return corrected_date.strftime("%Y-%m-%d %H:%M")
    return date_str

# Abrir JSON
with open('contaminantes_2022.json') as f:
    datos_2022 = json.load(f)

# Crear DataFrame vacío con MultiIndex (fecha, ubicación) y columnas como contaminantes
dates = [correct_time_format(date) for date in datos_2022['pollutionMeasurements']['date'].keys()]
locs = ['ACO', 'AJU', 'ATI', 'CAM', 'MON', 'CHO', 'COY', 'CUA', 'CUT', 'FAC', 'HGM', 'IZT', 'LLA', 'LPR', 'MER', 'NEZ', 'PED', 'SAG', 'SFE', 'SJA', 'TAH', 'TLA', 'TLI', 'UAX', 'UIZ', 'VIF', 'XAL', 'CCA', 'MGH', 'AJM', 'MPA', 'BJU', 'INN', 'GAM', 'FAR', 'SAC']
conts = ['NOX', 'O3']

# Crear MultiIndex para DataFrame
index = pd.MultiIndex.from_product([dates, locs], names=['Date', 'Location'])
columns = conts

# Inicializar DataFrame con NaN
data_df = pd.DataFrame(index=index, columns=columns)
data_df = data_df.astype(float)

# Extraer los datos de los contaminantes en las ubicaciones
for date in datos_2022['pollutionMeasurements']['date']:
    corrected_date = correct_time_format(date)
    for cont in conts:
        if cont in datos_2022['pollutionMeasurements']['date'][date]:
            for loc in locs:
                if loc in datos_2022['pollutionMeasurements']['date'][date][cont]:
                    aux = datos_2022['pollutionMeasurements']['date'][date][cont][loc]
                    if aux:
                        data_df.loc[(corrected_date, loc), cont] = float(aux)

# Reshape the DataFrame for analysis
data_df = data_df.reset_index()

# Convert 'Date' to datetime format for better handling
data_df['Date'] = pd.to_datetime(data_df['Date'])

# Drop rows with any NaN values
data_df.dropna(inplace=True)

# Scatter plots
plt.figure(figsize=(14, 6))
# Contemporaneous scatter plot
plt.subplot(4, 6, 1)
sns.scatterplot(x='NOX', y='O3', data=data_df)
plt.title('Diagrama de dispersión contemporaneo')
plt.xlabel('NOX')
plt.ylabel('O3')

for lag in range(1,24):
    # Lagged scatter plot
    data_df['O3_lagged'] = data_df.groupby('Location')['O3'].shift(lag)
    data_df.dropna(subset=['O3_lagged'], inplace=True)

    plt.subplot(4, 6, lag+1)
    sns.scatterplot(x='NOX', y='O3_lagged', data=data_df)
    plt.title(F'Diagrama de dispersión desfasado, lag = {lag}')
    plt.xlabel('NOX')
    plt.ylabel('O3 (desfasado)')

plt.tight_layout()
plt.show()