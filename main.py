"""
Main entry point for Volatility Regime Phase Map project.
"""
from volatility_regime_phase_map.data import load_price_data
from volatility_regime_phase_map.features import compute_returns, compute_rolling_volatility
from volatility_regime_phase_map.regime import classify_regimes
from volatility_regime_phase_map.visualization import plot_regime_phase_map

import matplotlib.pyplot as plt


def main():
    # Load data (replace with your data source or file)
    df = load_price_data()

    # Compute features
    df['returns'] = compute_returns(df['Close'])
    df['volatility'] = compute_rolling_volatility(df['returns'])

    # Drop rows with NaN in features
    df_clean = df.dropna(subset=['returns', 'volatility'])

    # Classify regimes
    df_clean['regime'], regime_labels, regime_colors = classify_regimes(df_clean[['returns', 'volatility']])

    # Plot
    fig = plot_regime_phase_map(df_clean, regime_labels, regime_colors)
    fig.savefig('regime_phase_map.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    main()
