import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = 'https://raw.githubusercontent.com/ghan61848-cloud/data/refs/heads/main/data.csv'

try:

    df = pd.read_csv(url)
    diagnoza = df['diagnosis']
    cechy = df['area_mean']
    liczba_probek = len(df)
    nazwy_kolumn = df.columns.tolist()

    
    print(f"Liczba próbek (wierszy) w pliku: {liczba_probek}")
    print(f"Nazwy kolumn: {nazwy_kolumn}")
    print(f"klasy M/B: {diagnoza}")    
    print(f"cecha area mean: {cechy}")
    plt.figure(figsize=(8, 6))
    sns.histplot(data=df, x=cechy, kde=True, color='skyblue')
    plt.title(f'Histogram dla cechy: {cechy}')
    plt.xlabel(cechy)
    plt.ylabel('Liczność (ilość próbek)')
    plt.show()
    # --- WYKRES 2: BOXPLOT
    plt.figure(figsize=(8, 6))

    sns.boxplot(data=df, x=diagnoza, y=cechy, palette='Set2')
    plt.title(f'Wykres pudełkowy: {cechy} z podziałem na klasy ({diagnoza})')
    plt.xlabel('Diagnoza (Klasa)')
    plt.ylabel(cechy)
    plt.show()



except Exception as e:
    print(f"Wystąpił błąd: {e}")



    