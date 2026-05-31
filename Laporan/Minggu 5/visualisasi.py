import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('dataset_final_ethereum_sosial.csv')
df['tanggal'] = pd.to_datetime(df['tanggal'])

# =========================
# 1. BOXPLOT COMPARISON
# =========================
order = ['Normal', 'Payday', 'Shopping Event', 'Major Holiday']

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

sns.boxplot(
    data=df,
    x='label_kategori',
    y='block_utilization_rate',
    order=order,
    ax=axes[0]
)

axes[0].set_title('Block Utilization Rate')
axes[0].set_xlabel('Kategori Event')
axes[0].set_ylabel('Block Utilization Rate')
axes[0].tick_params(axis='x', rotation=15)

sns.boxplot(
    data=df,
    x='label_kategori',
    y='avg_base_fee_gwei',
    order=order,
    ax=axes[1]
)

axes[1].set_title('Average Base Fee (Gwei)')
axes[1].set_xlabel('Kategori Event')
axes[1].set_ylabel('Base Fee (Gwei)')
axes[1].tick_params(axis='x', rotation=15)

plt.suptitle('Network Performance Distribution by Event Category')
plt.tight_layout()
plt.savefig('boxplot_event_comparison.png', dpi=300)
plt.close()


# =========================
# 2. ANNOTATED TIME SERIES
# =========================
plt.figure(figsize=(16, 6))

plt.plot(
    df['tanggal'],
    df['block_utilization_rate'],
    linewidth=0.8,
    label='Block Utilization Rate'
)

plt.plot(
    df['tanggal'],
    df['block_utilization_rate'].rolling(7).mean(),
    linewidth=2,
    label='7-Day Moving Average'
)

annotations = [
    ('2025-01-01', 'New Year'),
    ('2025-01-22', 'Imlek'),
    ('2025-11-11', '11.11'),
    ('2025-11-24', 'Black Friday'),
    ('2025-12-25', 'Christmas'),
]

for date_str, label in annotations:
    date = pd.Timestamp(date_str)
    value = df.loc[df['tanggal'] == date, 'block_utilization_rate']

    if not value.empty:
        plt.annotate(
            label,
            xy=(date, value.values[0]),
            xytext=(0, 25),
            textcoords='offset points',
            arrowprops=dict(arrowstyle='->'),
            ha='center',
            fontsize=9
        )

plt.title('Ethereum Block Utilization Rate 2025 with Event Annotations')
plt.xlabel('Tanggal')
plt.ylabel('Block Utilization Rate')
plt.legend()
plt.tight_layout()
plt.savefig('timeseries_annotated.png', dpi=300)
plt.close()


# =========================
# 3. BAR CHART CONGESTION PREMIUM
# =========================
premium_df = pd.DataFrame({
    'Kategori': ['Payday', 'Shopping Event', 'Major Holiday'],
    'Congestion Premium (%)': [-40.54, -92.37, 292.30]
})

plt.figure(figsize=(10, 6))
plt.barh(
    premium_df['Kategori'],
    premium_df['Congestion Premium (%)']
)

plt.axvline(0, linewidth=1)
plt.title('Congestion Premium by Event Category')
plt.xlabel('Congestion Premium (%)')
plt.ylabel('Kategori Event')

for index, value in enumerate(premium_df['Congestion Premium (%)']):
    plt.text(
        value,
        index,
        f'{value:.2f}%',
        va='center'
    )

plt.tight_layout()
plt.savefig('congestion_premium.png', dpi=300)
plt.close()

print('Visualisasi berhasil dibuat:')
print('1. boxplot_event_comparison.png')
print('2. timeseries_annotated.png')
print('3. congestion_premium.png')