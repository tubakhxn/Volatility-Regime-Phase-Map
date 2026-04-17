import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans

def classify_regimes(X, n_regimes=3, method='gmm'):
    """
    Classify regimes using clustering on returns and volatility.
    Returns regime labels, label names, and colors.
    """
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    if method == 'gmm':
        model = GaussianMixture(n_components=n_regimes, random_state=42)
        labels = model.fit_predict(X_scaled)
    else:
        model = KMeans(n_clusters=n_regimes, random_state=42)
        labels = model.fit_predict(X_scaled)
    # Order regimes by mean volatility
    means = X.assign(label=labels).groupby('label')['volatility'].mean().sort_values()
    order = means.index.values
    label_map = {old: new for new, old in enumerate(order)}
    labels = np.array([label_map[l] for l in labels])
    regime_labels = [
        'Low Volatility',
        'Medium Volatility',
        'High Volatility'
    ][:n_regimes]
    regime_colors = [
        '#1f77b4',  # blue
        '#ffeb3b',  # yellow
        '#d62728'   # red
    ][:n_regimes]
    return labels, regime_labels, regime_colors
