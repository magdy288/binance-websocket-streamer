
# Binance WebSocket Streamer Application

## Overview

This application streams candlestick data from the Binance API using WebSockets for real-time analysis or logging purposes. It writes incoming data into a CSV file for future reference.

## Installation

1. **Clone or download the repository**:
   ```bash
   git clone https://github.com/yourusername/binance-websocket-streamer.git
   ```

2. **Navigate to the project directory**:
   ```bash
   cd binance-websocket-streamer
   ```

3. **Sync the project dependencies using `uv`**:
    ```bash
    uv sync
    ```

4. **creates a virtual environment:**
    ```bash
    uv venv
    ```
5. **activate the environment**:
    - for (`Linux` or `macOS`):
        ```bash
        source .venv/bin/activate
        ```
    - for (`Windows`):
        ```bash
        .venv\Scripts\activate
        ```

6. **install dependencies from a `requirements.txt`**:
    ```bash
    uv pip install -r requirements.txt
    ```

## Usage/Examples

```bash
uv run app.py

Add the symbol, Example (btcusdt): <Add your asset>

Add the TimeFrame, Example 1m/5m/1h: <Add your TimeFrame>
```


## Configuration

You can configure the application by modifying `@app.py` and updating settings such as:
- The trading pair (`symbol`)
- Timeframe (`tf`)
- File path for storing CSV data (if needed)

### Example Configurations:

```python
# In @app.py, update these variables to match your requirements
symbol = 'btcusdt'
tf = '1h'

# Optionally, change the filename if desired:
filename = f'{symbol}_{tf}'
```

## CSV File Handling

The application writes data into a CSV file named after the trading pair and timeframe. The structure of the CSV file is designed to capture essential information for future analysis.

### Example CSV File Structure:

- `Pair`: Trading pair (e.g., BTC/USDT)
- `Minute`: Timeframe in 24-hour format
- `Open`: Opening price
- `Close`: Closing price
- `High`: Highest price during the timeframe
- `Low`: Lowest price during the timeframe
- `Volumes`: Volume of trades