from binance.client import Client as bnb_client
import statsmodels.api as sm
from datetime import datetime, timedelta
import pandas as pd 
import numpy as np


#
def get_binance_px(symbol, freq, start_ts = '2026-03-05', end_ts = '2026-03-18'):
    client = bnb_client(tld='US')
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


#
def get_px(coins, freq, start_ts, end_ts):
    px = {}

    for x in coins:
        datum = get_binance_px(x, freq, start_ts, end_ts)
        px[x] = datum.set_index('open_time')['close']
    
    px = pd.DataFrame(px).astype(float)
    px = px.reindex(pd.date_range(px.index[0],px.index[-1],freq=freq))
    ret = px.pct_change()

    return px, ret


#
def daily_returns(returns):
    """Aggregate hourly/simple returns to daily compounded returns."""
    if isinstance(returns, pd.Series):
        return returns.resample("D").apply(lambda x: (1 + x.dropna()).prod() - 1 if len(x.dropna()) else np.nan)
    return returns.resample("D").apply(lambda x: (1 + x).prod() - 1)


#
def annualized_sharpe(returns):
    """Annualized Sharpe ratio from daily returns using sqrt(252)."""
    daily = daily_returns(returns).dropna(how="all")
    if isinstance(daily, pd.Series):
        return daily.mean() / daily.std() * np.sqrt(252)
    return daily.mean() / daily.std() * np.sqrt(252)


#
def rolling_beta(stock_returns, market_returns, window=BETA_WINDOW, min_obs=BETA_MIN_OBS):
    """Compute causal rolling CAPM beta from daily returns.

    The beta estimated for day t is based only on completed days through t-1.
    It is then forward-filled to that day's hourly observations.
    """
    daily_stock = stock_returns.resample("D").agg(lambda x: (1 + x.dropna()).prod() - 1 if len(x.dropna()) else np.nan)
    daily_market = market_returns.resample("D").agg(lambda x: (1 + x.dropna()).prod() - 1 if len(x.dropna()) else np.nan).squeeze()

    # First calculate the beta using completed daily observations, then shift
    # it one full day so today's signal cannot use today's completed return.
    market_var = daily_market.rolling(window, min_periods=min_obs).var()

    betas_daily = pd.DataFrame(index=daily_stock.index, columns=daily_stock.columns, dtype=float)
    for col in daily_stock.columns:
        cov = daily_stock[col].rolling(window, min_periods=min_obs).cov(daily_market)
        betas_daily[col] = cov / market_var

    betas_daily = betas_daily.shift(1)

    # The shifted beta is the beta known at the start of each day.
    return betas_daily.reindex(stock_returns.index, method="ffill")


#
class BettingAgainstBeta:
    BETA_WINDOW = 60
    BETA_MIN_OBS = 30
    def __init__(self, window=BETA_WINDOW, min_obs=BETA_MIN_OBS):
        self.window = window
        self.min_obs = min_obs

    def estimate_beta(self, returns, market):
        return rolling_beta(returns, market, self.window, self.min_obs)

    def weights(self, beta_today):
        beta_today = beta_today.dropna()
        ranks = beta_today.rank(method="first")
        centered = ranks - ranks.mean()
        z = centered / centered.abs().sum()

        long = (-z).clip(lower=0)
        short = z.clip(lower=0)
        long /= long.sum()
        short /= short.sum()

        beta_long = (long * beta_today).sum()
        beta_short = (short * beta_today).sum()
        leverage_long = 1.0 / beta_long
        leverage_short = 1.0 / beta_short
        weights = leverage_long * long - leverage_short * short
        return weights, leverage_long, leverage_short


#
def moving_metric_momentum_matrix(ret, bm_ret, w=30):

    betaframe = pd.DataFrame(index=ret.index, columns=ret.columns)
    var = bm_ret['BTCUSDT'].rolling(w, min_periods=0).var().fillna(0)

    for col in ret.columns:
        cov = ret[col].rolling(w, min_periods=1).cov(bm_ret['BTCUSDT'])
        betaframe[col] = cov / var

    return betaframe.sub(betaframe.shift(1), axis=0)


#
def momentum_signal(beta_dir, threshold=0.01):
    signals = beta_dir.map(lambda x: -1 if x > threshold else (1 if x < threshold else 0))
    return signals


#
def get_drawdown():
    return


#
def get_ewma(ret:pd.DataFrame, window=0, w=30):
    ewma = ret.rolling(w, min_periods=int(w//2)).mean()
    return ewma


#
def trade(ret, signals):
    #utilize a lookback window of 24 to 24*7 periods
    trade_ret = ret * signals
    return trade_ret


#
def fee(weights, signals):
    turnover = weights.diff().abs()/weights.shape[0]
    sales = signals.where(signals==-1, 0)
    fee = turnover.mul(sales).fillna(0)
        
    return fee*.002


#
def weigh_portfolio(trades):
    weights = trades.abs().div(trades.abs().sum(axis=1), axis=0).fillna(0)
    #weighted_returns = (weights * p_ret).sum(axis=1)
    return weights


#
def optimal_weights(sigma,mu):
    wgt = np.linalg.inv(sigma) @ mu 
    wgt = wgt / np.abs(wgt).sum()
    return wgt


#
def eqvol_weights(sigma):
    wgt = 1/np.sqrt(np.diag(sigma))
    wgt = wgt / np.abs(wgt).sum()
    return wgt


#
def sr_weights(sigma,mu):
    wgt = mu / np.diag(sigma)
    wgt = wgt / np.abs(wgt).sum()
    return wgt.values


#
def eq_halves_weights(metric):
    #split df into LH dfs
    ranked = metric.sort_values() #sorts LH LR
    n = len(ranked)
    low = ranked.iloc[:n//2]
    high = ranked.iloc[n//2:]
    
    # Equal-halves-weighting
    low_w = pd.Series(1 / len(low), index=low.index)
    high_w = pd.Series(1 / len(high), index=high.index)

    metric_low = (low_w * low).sum()
    metric_high = (high_w * high).sum()

    # Scale each side to beta = ±1
    low_scale = 1.0 / metric_low
    high_scale = 1.0 / metric_high

    weights = pd.Series(0.0, index=ret.columns)
    weights.loc[low.index] = low_w * low_scale
    weights.loc[high.index] = -high_w * high_scale

    return weights


#
def SRDM(rets):
    #Standardized Rank-Demeaned portfolio
    hor = 1
    port = (-1.0*rets.rolling(hor,min_periods=1).mean()).rank()
    port = port.subtract(port.mean(), 0)
    port = port.divide(port.abs().sum(), 0)

    return port


#
def compute_weights(train_returns):
    """Estimate combination weights using TRAINING data only."""
    sigma = train_returns.cov()
    mu = train_returns.mean()
    weights = pd.DataFrame({
        'opt': optimal_weights(sigma, mu),
        'eqvol': eqvol_weights(sigma),
        'sr': sr_weights(sigma, mu),
    }, index=train_returns.columns)
    return weights


#
def get_turnover(port):
    """Turnover is based on changes in actual portfolio holdings."""
    return (port.fillna(0) - port.shift(1).fillna(0)).abs().sum(axis=1)


#
def compute_fees(portfolio_weights, dates, TRANSACTION_COST=0.002):
    """Charge 20 bps on changes in actual holdings at rebalancing dates."""
    reb = portfolio_weights.reindex(dates).dropna(how="all")
    turnover = get_turnover(reb)
    return turnover * TRANSACTION_COST


#
def deduct_fees(portfolio_returns, portfolio_weights):
    fees = compute_fees(portfolio_weights, portfolio_weights.index)
    return portfolio_returns.sub(fees, fill_value=0)


#
def normalize(w):
    normalized = w / w.abs().sum()
    return normalized



