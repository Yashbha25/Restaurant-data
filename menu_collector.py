import pandas as pd

def collect_menu():
    data=[{
        'Shop Name':'Starbucks Coffee Company',
        'Shop Code':'ChIJxwF5',
        'Name':'Iced Latte',
        'Description':'Fresh espresso with milk',
        'Price':'5.25'
    }]
    pd.DataFrame(data).to_excel('Menu_Sheet.xlsx',index=False)
