def generate_insights(df):
  print('----------  Observations  --------')

  # final results after processing all data

  missing = df.isnull().sum()
  max_missing_col = missing.idxmax()
  print(f'Column with most missing values: {max_missing_col}')

  num_df = df.select_dtypes(include="number")
  variances = num_df.var()
  high_var_col = variances.idxmax()
  print(f'Column with highest variation : {high_var_col}')

  corr = num_df.corr().abs()

  for col in corr.columns:
    corr.loc[col,col]=0

  max_pair = corr.unstack().idxmax()
  print(f"Strongest correlation pair: {max_pair[0]} and {max_pair[1]}") 