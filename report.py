def generate_report(df):
  with open('report.txt','w') as f:

    f.write('Data Analysis Report is as follows : ')

    f.write(f'Shape: {df.shape}')

    f.write('Columns: ')
    f.write(str(df.columns.tolist()))

    f.write('Missing values: ')
    f.write(str(df.isnull().sum()))

    f.write('Summary Statistics: ')
    f.write(str(df.describe()))

  print('Report generated : report.txt')