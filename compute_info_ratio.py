import numpy as np


def information_ratio(portfolio_returns, benchmark_returns, periods_per_year=252):
    """Compute the Information Ratio.

    Args:
        portfolio_returns: array-like of periodic portfolio returns (same frequency as benchmark).
        benchmark_returns: array-like of periodic benchmark returns.
        periods_per_year: number of periods per year (e.g., 252 for trading days, 12 for months).

    Returns:
        float: Information Ratio (annualized active return divided by annualized tracking volatility).
    """
    p = np.asarray(portfolio_returns)
    b = np.asarray(benchmark_returns)
    if p.shape != b.shape:
        raise ValueError("portfolio_returns and benchmark_returns must have the same shape")
    active = p - b
    mean_active = np.mean(active)
    # sample std (ddof=1) for unbiased estimator
    std_active = np.std(active, ddof=1)
    ann_mean_active = mean_active * periods_per_year
    ann_std_active = std_active * np.sqrt(periods_per_year)
    if ann_std_active == 0:
        return np.nan
    return ann_mean_active / ann_std_active


if __name__ == "__main__":
    # Quick deterministic example using daily returns
    np.random.seed(0)
    n = 252
    # benchmark: daily mean 0.02%, vol 1%
    b = np.random.normal(0.0002, 0.01, n)
    # portfolio adds 0.03% alpha and lower tracking error
    p = b + np.random.normal(0.0003, 0.005, n)
    ir = information_ratio(p, b)
    print(f"Information Ratio (daily -> annualized): {ir:.4f}")
