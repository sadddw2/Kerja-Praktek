import pandas as pd

df = pd.read_csv('dataset_final_ethereum_sosial.csv')

# Rata-rata per kategori
summary = df.groupby('label_kategori').agg(
    jumlah_hari=('tanggal', 'count'),
    avg_block_util=('block_utilization_rate', 'mean'),
    avg_fee_gwei=('avg_base_fee_gwei', 'mean'),
    avg_total_tx=('total_transaksi', 'mean')
).round(4)

print(summary)

print("\n===== CONGESTION PREMIUM =====")

baseline_fee = summary.loc['Normal', 'avg_fee_gwei']

for kategori in ['Payday', 'Shopping Event', 'Major Holiday']:
    if kategori in summary.index:

        event_fee = summary.loc[kategori, 'avg_fee_gwei']

        premium = (
            (event_fee - baseline_fee)
            / baseline_fee
        ) * 100

        print(f'\n{kategori}')
        print(f'Fee rata-rata : {event_fee:.4f} Gwei')
        print(f'Congestion Premium : {premium:.2f}%')