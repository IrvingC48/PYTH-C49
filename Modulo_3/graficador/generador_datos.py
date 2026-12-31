import pandas as pd

def obtener_datos():
    data = pd.read_csv('/Users/aypeira/Shofel/student_mental_health_burnout.csv')
    return data