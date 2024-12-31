#from x_coin_api_client import *
#import config

#api_key = 'REDACTED'
#secret_key = 'REDACTED'
#api = XCoinAPI(api_key, secret_key)

#rgParams = {
#        'endpoint': '/trade/btc_withdrawal',
#        'units':5,
#        'address':'REDACTED',
#        'currency':'USDT',
#        'net_type':'TRX',
#        'exchange_name':'upbit',
#        'cust_type_cd':'01',
#        'ko_name':'REDACTED',
#        'en_name':'REDACTED'
#        }

#rgParams = {
#        'endpoint': '/trade/btc_withdrawal',
#        'units':5,
#        'address':config.get_config('WALLET'),
#        'currency':'USDT',
#        'net_type':'TRX',
#        'exchange_name':'upbit',
#        'cust_type_cd':'01',
#        'ko_name':config.get_config('KO_NAME'),
#        'en_name':config.get_config('EN_NAME')
#        }
#result = api.xcoinApiCall(rgParams['endpoint'], rgParams)

#print(result)

import my_bithumb as bt
import config

bt.initialize()
bt.widthdraw_coin('USDT', 5, config.get_config('WALLET'), 'TRX')
