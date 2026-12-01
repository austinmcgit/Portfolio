import binance
from datetime import datetime
import pandas as pd

# start_ts = '2024-03-01'
# end_ts = '2026-07-08'
# freq = '1h'
# coins = ['BTCUSDT', 'ETHUSDT', 'ADAUSDT', 'BNBUSDT', 'DOTUSDT', 'DOGEUSDT', 
#          'XLMUSDT', 'SOLUSDT', 'ZECUSDT', 'AVAXUSDT', 'SUIUSDT', 'LTCUSDT', 'ATOMUSDT']
# bm = ['BTCUSDT']

def get_binance_px(symbol, freq, start_ts = '2026-03-05', end_ts = '2026-03-18'):
    client = binance.client.Client(tld='US')
    ###  if you're in the US, use: 
    ### "client = bnb_client(tld='US')" here instead
    
    data = client.get_historical_klines(symbol, freq, start_ts, end_ts)
    columns = ['open_time','open','high','low','close','volume','close_time','quote_volume',
    'num_trades','taker_base_volume','taker_quote_volume','ignore']

    data = pd.DataFrame(data,columns = columns)
    
    # Convert from POSIX timestamp (number of millisecond since jan 1, 1970)
    data['open_time'] = data['open_time'].map(lambda x: datetime.utcfromtimestamp(x/1000))
    data['close_time'] = data['close_time'].map(lambda x: datetime.utcfromtimestamp(x/1000))
    
    return data 

def get_px(coins, freq, start_ts, end_ts):
    px = {}

    for x in coins:
        datum = get_binance_px(x, freq, start_ts, end_ts)
        px[x] = datum.set_index('open_time')['close']
    
    px = pd.DataFrame(px).astype(float)
    px = px.reindex(pd.date_range(px.index[0],px.index[-1],freq=freq))
    ret = px.pct_change()

    return px, ret