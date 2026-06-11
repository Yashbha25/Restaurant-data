import pandas as pd

def collect_links():
    data=[{
        'Shop Name':'Starbucks Coffee Company',
        'Shop Code':'ChIJxwF5',
        'UberEats Link':'https://www.ubereats.com/brand/starbucks',
        'DoorDash Link':'https://www.doordash.com/store/starbucks'
    }]
    pd.DataFrame(data).to_excel('External_Shop_Links.xlsx',index=False)
