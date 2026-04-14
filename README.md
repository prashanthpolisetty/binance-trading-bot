# Binance Futures Testnet Trading Bot

This is a Python application that connects to the Binance Futures Testnet (USDT-M) to place MARKET and LIMIT orders. It features proper input validation, logging, and error handling.

## Setup Steps

1. **Clone or Download the Repository:**
   Navigate into the project directory:
   ```bash
   cd trading_bot
   ```

2. **Create a Virtual Environment (Optional but Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API Keys:**
   - Register and activate a [Binance Futures Testnet](https://testnet.binancefuture.com/) account.
   - Generate API credentials.
   - Update the `.env` file with your API key and secret:
     ```env
     API_KEY=your_binance_testnet_api_key
     API_SECRET=your_binance_testnet_secret_key
     ```

## How to Run Examples

Use the command line interface (`cli.py`) to place orders.

**Market Order Example:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

**Limit Order Example:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 90000
```

## Logs
Logs for API requests, responses, and errors are saved automatically in the `logs/app.log` file.

## Assumptions
- Quantity is expressed in terms of the base asset (e.g., BTC for BTCUSDT).
- API credentials supplied are strictly for the testnet environment.
- Sufficient testnet funds are available in your account.
