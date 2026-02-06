def profile_dataset(df):
  print('---------  Dataset Schema Profile  ----------')

  print(f'Colums: {df.columns.tolist()}')
  # print(df.columns.tolist())
  print()

  print(f'Data Types: {df.dtypes}')
  # print(df.dtypes)
  print()

  print(f'Missing Values: {df.isnull().sum()}')
  # print()
  print()

  print(f'Unique Values Count: {df.nunique()}')
  print()

  print(f'Numeric Summary: {df.describe()}')
  print() 