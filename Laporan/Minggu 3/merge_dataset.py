import pandas as pd

df_blockchain = pd.read_csv('ethereum_daily_2025.csv')
df_blockchain['tanggal'] = pd.to_datetime(df_blockchain['tanggal'])

df_kalender = pd.read_excel('kalender_sosial_2025.xlsx')
df_kalender['tanggal'] = pd.to_datetime(df_kalender['tanggal'])

df = pd.merge(
    df_blockchain,
    df_kalender,
    on='tanggal',
    how='left'
)

df['kategori_event'] = df['kategori_event'].fillna(0).astype(int)
df['is_event'] = df['is_event'].fillna(0).astype(int)
df['nama_event'] = df['nama_event'].fillna('Normal')

label_map = {
    0: 'Normal',
    1: 'Payday',
    2: 'Shopping Event',
    3: 'Major Holiday'
}

df['label_kategori'] = df['kategori_event'].map(label_map)

print(f"Total baris: {len(df)}")
print(df['label_kategori'].value_counts())
print(f"Missing values: {df.isnull().sum().sum()}")

df.to_csv(
    'dataset_final_ethereum_sosial.csv',
    index=False
)

print("Dataset final tersimpan!")