import pandas as pd


def getdata():
  return pd.read_csv("data/student_data.csv")
 

def fetch_dataset(path):

  # the given dataset is being loaded 
  print('...........Loading Dataset...........')

  #store the loaded dataset
  df = getdata()

  #fetch number of rows and columns from dataset
  r,c = df.shape
  print("Dataset loading  process successfully completed!")
  print()
  print(f'Rows: {r}, Columns: {c}')

  return df