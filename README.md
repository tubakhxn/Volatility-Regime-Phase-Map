
# Volatility Regime Phase Map

##  Dev/Creator: tubakhxn

## 📈 What is this project about?
This Python project classifies financial market regimes (e.g., low/high volatility, trending/sideways) using clustering and visualizes them as a color-coded phase map. It helps traders, analysts, and researchers quickly identify and interpret different market conditions from historical price data.

**Key Features:**
- Loads historical price data (CSV or synthetic demo)
- Computes rolling volatility and returns
- Classifies regimes using clustering (Gaussian Mixture or KMeans)
- Visualizes price with regime-colored background and volatility subplot
- Smooth regime transitions and quant-style chart
- Modular code structure
- Exports charts as PNG

##  How to fork and run

1. **Fork this repository**
   - Click the "Fork" button on GitHub to create your own copy.
2. **Clone your fork**
   ```bash
   git clone https://github.com/your-username/Volatility-Regime-Phase-Map.git
   cd Volatility-Regime-Phase-Map
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the project**
   ```bash
   python main.py
   ```
   By default, it uses synthetic data. To use your own data, edit `load_price_data()` in `volatility_regime_phase_map/data.py` to load your CSV file.

##  Output
- `regime_phase_map.png`: Clean, quant-style visualization with regime coloring and legend.

##  Project Structure
- `main.py` — Main entry point
- `volatility_regime_phase_map/`
  - `data.py` — Data loading
  - `features.py` — Feature engineering
  - `regime.py` — Regime classification
  - `visualization.py` — Plotting

---

**Dev/Creator:** tubakhxn
