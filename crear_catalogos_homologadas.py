import pandas as pd
import numpy as np
import warnings
from tqdm import tqdm
warnings.filterwarnings("ignore")

#------------------------------------------------ Base de homologación de agebs
homologacion = pd.read_excel("panel_crosswalk_maestro.xlsx")
homologacion = homologacion[['cve_ageb', 'cve_ageb_2024', 'ageb_ce_1999', 'ageb_ce_2004', 'ageb_ce_2009',
                             'ageb_ce_2014', 'ageb_ce_2019', 'n_ageb_ce_1999', 'n_ageb_ce_2004', 'n_ageb_ce_2009', 
                             'n_ageb_ce_2014', 'n_ageb_ce_2019']]

df_homologado = []
for j in tqdm(["1999" , "2004", "2009", "2014", "2019"]):
    df = homologacion[['cve_ageb_2024', 'ageb_ce_' + j]]
    
    df = df.dropna()
    df['ageb_ce_'+j] = df['ageb_ce_'+j].fillna('').str.split(';')
    df = df.explode('ageb_ce_' + j)
    df['ageb_original'] = df['ageb_ce_' + j]
    df = df[['cve_ageb_2024', 'ageb_original']]
    df['censo'] = j
    df_homologado.append(df)
    del j, df


df_homologado = pd.concat(df_homologado, axis=0)
df_homologado.to_excel("catalogo_homologado_geoespacial_censos1999_a_2024.xlsx", index=False)












