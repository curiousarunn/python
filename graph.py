import matplotlib.pyplot as plt
import numpy as np

# Data points (Time in milliseconds)
# Ye wahi data hai jo humne paper mein use kiya hai
algorithms = ['Otsu\n(Thresholding)', 'Quadtree\n(Proposed)', 'K-Means\n(Clustering)']
times = [5.35, 90.86, 1769.97]
colors = ['#2ecc71', '#3498db', '#e74c3c'] # Green, Blue, Red

plt.figure(figsize=(10, 6))
bars = plt.bar(algorithms, times, color=colors, width=0.5)

# Bars ke upar values likhna taaki graph clear dikhe
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 20, f'{yval} ms',
             ha='center', va='bottom', fontweight='bold', fontsize=12)


# Styling - Graph ko professional look dene ke liye
plt.ylabel('Execution Time (milliseconds) - Log Scale', fontsize=12)
plt.title('Performance Comparison: Speed of Segmentation Algorithms', fontsize=14, fontweight='bold')
plt.yscale('log') # Log scale isliye kyunki difference bahut bada hai (5ms vs 1700ms)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Speedup Note - Ye highlight karega ki humara method fast hai
plt.text(1, 500, "Proposed Method is\n~19x Faster than K-Means",
         bbox=dict(facecolor='yellow', alpha=0.2), ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('execution_time_analysis.png', dpi=300)
print("Graph saved as 'execution_time_analysis.png'")
# Note: Since I cannot display the image directly from this code block in this interface,
# I will simulate the process. You can run this locally to get the image file.