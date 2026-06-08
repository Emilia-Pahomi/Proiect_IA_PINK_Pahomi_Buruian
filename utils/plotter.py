import matplotlib.pyplot as plt
import os

os.makedirs("plots", exist_ok=True)

def genereaza_grafic_cost_curent(nume_set, nume_alg, cost, timp):
    """Generează graficul Bar Chart optimizat pentru fereastră separată (mare)"""
    # Dimensiuni mari pentru o fereastră pop-up clară
    plt.figure(figsize=(7, 4.5), facecolor='white')
    ax = plt.axes()
    ax.set_facecolor('white')
    
    plt.bar([nume_alg], [cost], color='#2b82ea', width=0.4, edgecolor='#1a5cb8', zorder=3)
    
    plt.title(f"{nume_set}\n— {nume_alg} —", fontsize=12, fontweight='bold', pad=15)
    plt.ylabel("Cost", fontsize=11)
    
    # Caseta cu detalii poziționată perfect central pe bară
    plt.text(0, cost * 0.5, f"Cost: {cost:.2f}\nTimp: {timp:.4f}s", 
             fontsize=10, color='#1e293b', fontweight='bold', ha='center',
             bbox=dict(boxstyle="round,pad=0.4", fc="#f1f5f9", ec="#cbd5e1", alpha=0.95))

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#475569')
    ax.spines['bottom'].set_color('#475569')
    ax.yaxis.grid(True, linestyle='--', alpha=0.3, color='gray')
    
    plt.ylim(0, cost * 1.15)
    plt.tight_layout()
    
    cale = "plots/current_cost_large.png"
    plt.savefig(cale, dpi=120, facecolor='white')
    plt.close()
    return cale

def genereaza_scatter_benchmark(istoric_sesiune):
    """Generează graficul de tip Scatter optimizat pentru fereastră separată"""
    if not istoric_sesiune:
        return None
        
    plt.figure(figsize=(6, 4.2), facecolor='white')
    ax = plt.axes()
    
    timpi = [r['timp'] for r in istoric_sesiune]
    costuri = [r['cost'] for r in istoric_sesiune]
    ids = [r['id'] for r in istoric_sesiune]
    
    plt.scatter(timpi, costuri, color='#f59e0b', s=80, edgecolors='#b45309', zorder=3)
    
    for i, txt in enumerate(ids):
        plt.annotate(f"{txt}", (timpi[i], costuri[i]), xytext=(6, 6), 
                     textcoords='offset points', fontsize=9, fontweight='bold')

    plt.title("Benchmark sesiune — cost vs timp", fontsize=12, fontweight='bold', pad=12)
    plt.xlabel("Timp consumat (s)", fontsize=10)
    plt.ylabel("Cost final", fontsize=10)
    
    ax.grid(True, linestyle='--', alpha=0.5, color='gray')
    plt.tight_layout()
    
    cale = "plots/scatter_bench_large.png"
    plt.savefig(cale, dpi=120, facecolor='white')
    plt.close()
    return cale