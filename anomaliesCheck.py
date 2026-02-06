def find_anomalies(df):
  print('---------- Check For Anomalies -----------')

  numeric_df = df.select_dtypes(include="number")

  for col in numeric_df.columns:

    # check for values by ignoring very small and very large values
    # IQR = interquartile range
    IQR = numeric_df[col].quantile(0.75)-numeric_df[col].quantile(0.25)

    # get lower limit 
    # product with 1.5 to separate normal variation from unusual values
    l = numeric_df[col].quantile(0.25) - 1.5*IQR

    # get higher limit
    h = numeric_df[col].quantile(0.75)+1.5*IQR 

    # check for anomalies (values far away from low and high values)
    outliers = (numeric_df[col] <l) | (numeric_df[col]>h)

    print(f'{col} : {len(outliers)} anomalies') 