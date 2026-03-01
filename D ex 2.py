import matplotlib.pyplot as plt
import numpy as np

# Dataset
month_number  = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
facecream     = [2500, 2630, 2140, 3400, 3600, 2760, 2980, 3700, 3540, 1990, 2340, 2900]
facewash      = [1500, 1200, 1340, 1130, 1740, 1555, 1120, 1400, 1780, 1890, 2100, 1760]
toothpaste    = [5200, 5100, 4550, 5870, 4560, 4890, 4780, 5860, 6100, 8300, 7300, 7400]
bathingsoap   = [9200, 6100, 9550, 8870, 7760, 7490, 8980, 9960, 8100, 10300, 13300, 14400]
shampoo       = [1200, 2100, 3550, 1870, 1560, 1890, 1780, 2860, 2100, 2300, 2400, 1800]
moisturizer   = [1500, 1200, 1340, 1130, 1740, 1555, 1120, 1400, 1780, 1890, 2100, 1760]
total_units   = [21100, 18330, 22470, 22270, 20960, 20140, 29550, 36140, 23400, 26670, 41280, 30020]
total_profit  = [211000, 183300, 224700, 222700, 209600, 201400, 295500, 361400, 234000, 266700, 412800, 300200]

month_labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

# ── Chart 1: Company Profit Per Month ──────────────────────────────────────
fig1, ax1 = plt.subplots(figsize=(12, 5))
fig1.patch.set_facecolor('#1a1a2e')
ax1.set_facecolor('#16213e')

bars = ax1.bar(month_labels, total_profit, color=plt.cm.plasma(np.linspace(0.2, 0.9, 12)),
               edgecolor='white', linewidth=0.5, zorder=3)

ax1.set_title('Company Profit Per Month', fontsize=16, fontweight='bold',
              color='white', pad=15)
ax1.set_xlabel('Month', color='white', fontsize=11)
ax1.set_ylabel('Profit (₹)', color='white', fontsize=11)
ax1.tick_params(colors='white')
ax1.spines[:].set_color('#444466')
ax1.yaxis.grid(True, color='#334', linestyle='--', alpha=0.5, zorder=0)
ax1.set_axisbelow(True)

for bar, val in zip(bars, total_profit):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3000,
             f'₹{val:,}', ha='center', va='bottom', fontsize=7, color='white')

plt.tight_layout()
plt.savefig('chart1_profit_per_month.png', dpi=150, bbox_inches='tight')
plt.show()
print("Chart 1 saved: chart1_profit_per_month.png")


# ── Chart 2: Sales of All Products Per Month ───────────────────────────────
products = ['Face Cream', 'Face Wash', 'Toothpaste', 'Bathing Soap', 'Shampoo', 'Moisturizer']
sales_data = [facecream, facewash, toothpaste, bathingsoap, shampoo, moisturizer]
colors = ['#ff6b6b','#ffd93d','#6bcb77','#4d96ff','#ff922b','#cc5de8']

fig2, ax2 = plt.subplots(figsize=(14, 6))
fig2.patch.set_facecolor('#0f3460')
ax2.set_facecolor('#16213e')

x = np.arange(len(month_labels))
width = 0.13

for i, (product, data, color) in enumerate(zip(products, sales_data, colors)):
    offset = (i - len(products)/2 + 0.5) * width
    ax2.bar(x + offset, data, width, label=product, color=color, alpha=0.9,
            edgecolor='white', linewidth=0.3, zorder=3)

ax2.set_title('Sales Data of All Products Per Month', fontsize=16, fontweight='bold',
              color='white', pad=15)
ax2.set_xlabel('Month', color='white', fontsize=11)
ax2.set_ylabel('Units Sold', color='white', fontsize=11)
ax2.set_xticks(x)
ax2.set_xticklabels(month_labels)
ax2.tick_params(colors='white')
ax2.spines[:].set_color('#334466')
ax2.yaxis.grid(True, color='#334', linestyle='--', alpha=0.5, zorder=0)
ax2.set_axisbelow(True)
legend = ax2.legend(loc='upper left', framealpha=0.3, labelcolor='white',
                    facecolor='#1a1a2e', edgecolor='#555')
plt.setp(legend.get_texts(), color='white')

plt.tight_layout()
plt.savefig('chart2_all_products_sales.png', dpi=150, bbox_inches='tight')
plt.show()
print("Chart 2 saved: chart2_all_products_sales.png")


# ── Chart 3: Face Cream vs Face Wash Per Month ─────────────────────────────
fig3, ax3 = plt.subplots(figsize=(12, 5))
fig3.patch.set_facecolor('#1a1a2e')
ax3.set_facecolor('#16213e')

ax3.plot(month_labels, facecream, marker='o', linewidth=2.5, markersize=8,
         color='#ff6b6b', label='Face Cream', zorder=3)
ax3.plot(month_labels, facewash,  marker='s', linewidth=2.5, markersize=8,
         color='#ffd93d', label='Face Wash',  zorder=3)

ax3.fill_between(month_labels, facecream, alpha=0.15, color='#ff6b6b')
ax3.fill_between(month_labels, facewash,  alpha=0.15, color='#ffd93d')

for i, (fc, fw) in enumerate(zip(facecream, facewash)):
    ax3.annotate(str(fc), (month_labels[i], fc), textcoords='offset points',
                 xytext=(0, 8), ha='center', fontsize=7.5, color='#ff6b6b')
    ax3.annotate(str(fw), (month_labels[i], fw), textcoords='offset points',
                 xytext=(0, -14), ha='center', fontsize=7.5, color='#ffd93d')

ax3.set_title('Face Cream vs Face Wash Sales Per Month', fontsize=16,
              fontweight='bold', color='white', pad=15)
ax3.set_xlabel('Month', color='white', fontsize=11)
ax3.set_ylabel('Units Sold', color='white', fontsize=11)
ax3.tick_params(colors='white')
ax3.spines[:].set_color('#444466')
ax3.yaxis.grid(True, color='#334', linestyle='--', alpha=0.5, zorder=0)
ax3.set_axisbelow(True)
legend3 = ax3.legend(framealpha=0.3, facecolor='#1a1a2e', edgecolor='#555')
plt.setp(legend3.get_texts(), color='white')

plt.tight_layout()
plt.savefig('chart3_facecream_vs_facewash.png', dpi=150, bbox_inches='tight')
plt.show()
print("Chart 3 saved: chart3_facecream_vs_facewash.png")

