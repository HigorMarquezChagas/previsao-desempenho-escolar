import argparse
from pathlib import Path
import pandas as pd
import joblib
def prever(age,studytime,absences,G1,G2):
    modelo=joblib.load(Path(__file__).resolve().parents[1]/'modelos/melhor_modelo.joblib')
    dados=pd.DataFrame([[age,studytime,absences,G1,G2]],columns=['age','studytime','absences','G1','G2'])
    previsao = float(modelo.predict(dados)[0])
    return min(max(previsao, 0.0), 20.0)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for campo in ['age','studytime','absences','G1','G2']:
        parser.add_argument('--'+campo,type=int,required=True)
    a=parser.parse_args()
    if not (15<=a.age<=22 and 1<=a.studytime<=4 and a.absences>=0 and 0<=a.G1<=20 and 0<=a.G2<=20):
        parser.error('Confira idade, categoria de estudo, faltas e notas de 0 a 20.')
    print(f'Nota prevista: {prever(**vars(a)):.2f}')
