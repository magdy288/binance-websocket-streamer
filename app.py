import json
import asyncio
import websockets
from datetime import datetime
from time import sleep
import csv

symbol = input('Add the symbol, Example (btcusdt): ')
tf = input('Add the TimeFrame, Example 1m/5m/1h: ')

def create_csv_file(filename):
    with open(f'{filename}.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Pair', 'Minute', 'Open', 'Close', 'High', 'Low', 'Volumes'])
    return f'{filename}.csv'


async def run_websocket(symbol, tf):
    url = f"wss://fstream.binance.com/stream?streams={symbol}@kline_{tf}"
    async with websockets.connect(url, ping_timeout=None, max_size=1000000) as ws:
        headers = {
            'method': 'SUBSCRIBE',
            'params': [f'{symbol}@kline_{tf}'],
            'id': 1
        }
        await ws.send(json.dumps(headers))
        
        filename = create_csv_file(f'{symbol}_{tf}')
        existing_rows = set()
        
        while True:
            msg = await ws.recv()
            if not msg:
                continue
            
            raw_data = json.loads(msg)
            if 'data' in raw_data:
                
                data = raw_data['data']

                pair = data['s']
                candle = data['k']
                dt_format = '%Y-%m-%d %H:%M:%S:%f'
                event_time = datetime.fromtimestamp(data['E'] / 1000).strftime(dt_format)
                minute = datetime.fromtimestamp(candle['t'] / 1000)
                price_stub = '{:.2f}'
                col_width = 8
                
                open_price = f'{price_stub.format(float(candle['o']))}{' ' * (col_width - len(price_stub.format(float(candle['o']))))}'
                close_price = f'{price_stub.format(float(candle['c']))}{' ' * (col_width - len(price_stub.format(float(candle['c']))))}'
                high_price = f'{price_stub.format(float(candle['h']))}{' ' * (col_width - len(price_stub.format(float(candle['h']))))}'
                low_price = f'{price_stub.format(float(candle['l']))}{' ' * (col_width - len(price_stub.format(float(candle['l']))))}'
                volume = f'{price_stub.format(float(candle['v']))}{' ' * (col_width - len(price_stub.format(float(candle['v']))))}'
                
                key = (pair, minute)
                if key not in existing_rows:
                    existing_rows.add(key)
                    
                    with open(filename, mode='a', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow([pair, minute, json.dumps(float(open_price)), 
                                            json.dumps(float(close_price)), 
                                            json.dumps(float(high_price)), 
                                            json.dumps(float(low_price)), 
                                            json.dumps(float(volume))
                                            ])
                
                print(f'[{event_time}] {pair} - minute: {minute} | open: {open_price} | close: {close_price} | '
                    f'high: {high_price} | low: {low_price} | volume: {volume}')
                
            else:
                print(f"Received unexpected message structure from WebSocket: {msg}")
            




if __name__ == '__main__':
    asyncio.run(run_websocket(symbol, tf))
