import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

def plot_regime_phase_map(df, regime_labels, regime_colors):
    """
    Plot price with background colored by regime and volatility subplot.
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(14, 8), gridspec_kw={'height_ratios': [3, 1]})
    # Custom colormap for smooth transitions
    cmap = LinearSegmentedColormap.from_list('regime_cmap', regime_colors, N=256)
    # Regime background
    regime_smooth = np.convolve(df['regime'], np.ones(10)/10, mode='same')
    ax1.plot(df.index, df['Close'], label='Price', color='black', lw=1.5)
    im = ax1.imshow(regime_smooth[np.newaxis, :], aspect='auto', cmap=cmap,
                   extent=[df.index[0], df.index[-1], ax1.get_ylim()[0], ax1.get_ylim()[1]],
                   alpha=0.3, interpolation='bilinear')
    # Legend
    from matplotlib.patches import Patch
    legend_patches = [Patch(color=regime_colors[i], label=regime_labels[i]) for i in range(len(regime_labels))]
    ax1.legend(handles=legend_patches + [ax1.lines[0]], loc='upper left')
    ax1.set_ylabel('Price')
    ax1.set_title('Market Regimes Phase Map')
    # Volatility subplot
    ax2.plot(df.index, df['volatility'], color='purple', lw=1.2, label='Volatility')
    ax2.set_ylabel('Volatility')
    ax2.set_xlabel('Date')
    ax2.legend()
    fig.tight_layout()
    return fig
