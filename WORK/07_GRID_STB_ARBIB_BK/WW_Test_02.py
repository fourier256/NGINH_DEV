import my_bithumb as bt

bt.initialize()
result = bt.withdraw_coin('USDT', 'REDACTED', 5, 'TRX', None)
print(result)
