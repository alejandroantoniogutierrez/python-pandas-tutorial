print('Hello World')
import pandas as pd 
data_frame = pd.read_csv('.learn/assets/pokemon_data.csv')
print(data_frame)

data = pd.Series([23,45,7,34,6,63,36,78,54,34])
print(data)

date = pd.date_range('2021-05-01' , '2021-05-12')
print(date)

my_series = pd.Series([2, 4, 6, 8, 10])
print(my_series.apply(lambda x : x/2))

data = [["Toyota", "Corolla", "Blue"], ["Ford", "K", "Yellow"], ["Porsche", "Cayenne", "White"]]
df = pd.DataFrame(data , columns=['Brand', 'Model', 'Color'])
# df_2 = pd.DataFrame ({
#     'Brand' : ['Toyota', 'Ford', 'Porche'],
#     'Model' :['Corolla', 'K', 'Cayenne', '],
#     'Color' : ['Blue', 'Yellow', 'White', 'Red]
# })
print(df)

data = [
    { 
        "brand": "Toyota", 
        "model": "Corolla",
        "color": "Blue"
    },
    {
        "brand": "Ford", 
        "model": "K",
        "color": "Yellow"
    },
    {
        "brand": "Porsche", 
        "model": "Cayenne",
        "color": "White"
    },
    {   "brand": "Tesla", 
        "model": "Model S",
        "color": "Red"
    }
]

df_2 = pd.DataFrame(data)
print(df_2)


print(data_frame.iloc[133,6])
print(data_frame.head(3))
print(data_frame.tail(3))
print(data_frame[["Name","Type 1"]].head(10))
print(data_frame.loc[data_frame['Attack'] >80] )

print(len(data_frame.loc[data_frame['Legendary'] == True]))

baby_names = pd.read_csv(".learn/assets/us_baby_names_right.csv")
print(baby_names.head())

baby_names.pop('Unnamed: 0')
print(baby_names.head())

print(baby_names.value_counts('Gender'))

grouped = baby_names.groupby('Name').sum()
print(len(grouped))


