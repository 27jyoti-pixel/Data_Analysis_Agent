import matplotlib.pyplot as plt
import seaborn as sns

def generate_visuals(df):
  print('Generating visualizations......')
  print()
  
  numeric_df = df.select_dtypes(include='number')

  # generates histogram
  numeric_df.hist(figsize=(10,8))
  plt.tight_layout() 
  plt.show()

  # generating heatmap
  plt.figure(figsize=(8,6))
  sns.heatmap(numeric_df.corr(),annot=True,cmap="coolwarm")
  plt.title('Correlation Heatmap')
  plt.show()

  # generating i.e displaying plot
  col = numeric_df.columns.tolist()
  if len(col)>=2:
    sns.scatterplot(x=col[0],y=col[1],data=numeric_df)
    plt.title(f'{col[0]} vs {col[1]}')
    plt.show()