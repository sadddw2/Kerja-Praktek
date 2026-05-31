import pandas as pd
from scipy import stats

df = pd.read_csv('dataset_final_ethereum_sosial.csv')

normal_days = df[df['is_event'] == 0]['block_utilization_rate']
event_days = df[df['is_event'] == 1]['block_utilization_rate']
payday_days = df[df['kategori_event'] == 1]['block_utilization_rate']
shopping_days = df[df['kategori_event'] == 2]['block_utilization_rate']
holiday_days = df[df['kategori_event'] == 3]['block_utilization_rate']

# Uji statistik
stat_n, p_normal = stats.shapiro(normal_days.sample(min(50, len(normal_days)), random_state=42))
t_stat, p_ttest = stats.ttest_ind(event_days, normal_days, equal_var=False)
f_stat, p_anova = stats.f_oneway(normal_days, payday_days, shopping_days, holiday_days)
u_stat, p_mw = stats.mannwhitneyu(event_days, normal_days, alternative='two-sided')

pooled_std = ((normal_days.std()**2 + event_days.std()**2) / 2) ** 0.5
cohens_d = (event_days.mean() - normal_days.mean()) / pooled_std

hasil_statistik = pd.DataFrame({
    'uji_statistik': ['Shapiro-Wilk', 'Independent T-Test', 'One-Way ANOVA', 'Mann-Whitney U', "Cohen's d"],
    'perbandingan': ['Normal Days', 'Event vs Normal', 'Normal vs Payday vs Shopping vs Holiday', 'Event vs Normal', 'Event vs Normal'],
    'statistik': [stat_n, t_stat, f_stat, u_stat, cohens_d],
    'p_value': [p_normal, p_ttest, p_anova, p_mw, None],
    'kesimpulan': [
        'Data normal' if p_normal >= 0.05 else 'Data tidak normal',
        'H0 ditolak' if p_ttest < 0.05 else 'H0 gagal ditolak',
        'H0 ditolak' if p_anova < 0.05 else 'H0 gagal ditolak',
        'H0 ditolak' if p_mw < 0.05 else 'H0 gagal ditolak',
        '<0.2 kecil, 0.5 sedang, >0.8 besar'
    ]
})

# Congestion Premium
summary = df.groupby('label_kategori').agg(
    jumlah_hari=('tanggal', 'count'),
    avg_block_util=('block_utilization_rate', 'mean'),
    avg_fee_gwei=('avg_base_fee_gwei', 'mean'),
    avg_total_tx=('total_transaksi', 'mean')
).round(4)

baseline_fee = summary.loc['Normal', 'avg_fee_gwei']

summary['congestion_premium_%'] = ((summary['avg_fee_gwei'] - baseline_fee) / baseline_fee * 100).round(2)

with pd.ExcelWriter('hasil_uji_statistik_minggu4.xlsx') as writer:
    hasil_statistik.to_excel(writer, sheet_name='Uji Statistik', index=False)
    summary.to_excel(writer, sheet_name='Congestion Premium')

print('File berhasil dibuat: hasil_uji_statistik_minggu4.xlsx')
print(hasil_statistik)
print(summary)