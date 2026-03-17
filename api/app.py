from flask import Flask, request, jsonify
from flask_cors import CORS
import akshare as ak
import pandas as pd
import numpy as np
from scipy.optimize import minimize
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# 股票配置
STOCKS = {
    '600519': '贵州茅台',
    '300750': '宁德时代',
    '601318': '中国平安',
    '600036': '招商银行',
    '300059': '东方财富',
    '000858': '五粮液',
    '000333': '美的集团',
    '600276': '恒瑞医药',
}

def fetch_stock_data(stock_code, days=252):
    """获取股票历史数据"""
    try:
        end_date = datetime.now().strftime("%Y%m%d")
        start_date = (datetime.now() - timedelta(days=days)).strftime("%Y%m%d")
        
        df = ak.stock_zh_a_hist(
            symbol=stock_code,
            period="daily",
            start_date=start_date,
            end_date=end_date,
            adjust="qfq"
        )
        
        if not df.empty:
            df['date'] = pd.to_datetime(df['日期'])
            df = df.set_index('date')
            return df['收盘']
    except Exception as e:
        print(f"Error fetching {stock_code}: {e}")
    return None

def calculate_returns(prices):
    """计算对数收益率"""
    returns = np.log(prices / prices.shift(1))
    return returns.dropna()

def optimize_portfolio(prices):
    """
    马科维茨投资组合优化
    目标：最大化夏普比率
    """
    returns = calculate_returns(prices)
    mean_returns = returns.mean().values * 252
    cov_matrix = returns.cov().values * 252
    
    n_assets = len(prices.columns)
    
    def negative_sharpe(weights):
        port_return = np.sum(mean_returns * weights)
        port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
        sharpe = (port_return - 0.025) / port_vol  # 无风险利率 2.5%
        return -sharpe
    
    constraints = {'type': 'eq', 'fun': lambda x: np.sum(x) - 1}
    bounds = tuple((0, 1) for _ in range(n_assets))
    initial_weights = [1.0 / n_assets] * n_assets
    
    result = minimize(
        negative_sharpe,
        initial_weights,
        method='SLSQP',
        bounds=bounds,
        constraints=constraints
    )
    
    if result.success:
        opt_weights = result['x']
        port_return = np.sum(mean_returns * opt_weights)
        port_vol = np.sqrt(np.dot(opt_weights.T, np.dot(cov_matrix, opt_weights)))
        sharpe = (port_return - 0.025) / port_vol
        
        return {
            'weights': dict(zip(prices.columns, opt_weights)),
            'return': float(port_return),
            'volatility': float(port_vol),
            'sharpe': float(sharpe),
        }
    else:
        return None

@app.route('/api/optimize', methods=['POST'])
def optimize():
    """投资组合优化 API"""
    try:
        data = request.json
        stock_codes = data.get('stocks', [])
        days = data.get('days', 252)
        
        if len(stock_codes) < 2:
            return jsonify({
                'success': False,
                'error': '至少需要 2 只股票'
            })
        
        # 获取价格数据
        prices_dict = {}
        for code in stock_codes:
            prices = fetch_stock_data(code, days)
            if prices is not None:
                prices_dict[STOCKS.get(code, code)] = prices
        
        if not prices_dict:
            return jsonify({
                'success': False,
                'error': '无法获取股票数据'
            })
        
        prices_df = pd.DataFrame(prices_dict)
        
        # 优化
        result = optimize_portfolio(prices_df)
        
        if result:
            return jsonify({
                'success': True,
                'data': result
            })
        else:
            return jsonify({
                'success': False,
                'error': '优化失败'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
