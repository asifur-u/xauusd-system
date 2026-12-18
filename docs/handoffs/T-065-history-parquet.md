# T-065 handoff

`src/xauusd/data/history_parquet.py`: XAUUSD/XAGUSD via injected MT5; BTC/ETH via injected public fetch. Tests fake both. Empty or bad OHLC is DATA UNAVAILABLE. SOL rejected. No API keys. ParquetSink protocol (memory in tests); pyarrow not added.

No BUY/SELL. No order. Do not merge.
