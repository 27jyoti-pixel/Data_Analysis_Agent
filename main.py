from modules.fetch import fetch_dataset 
from modules.profiler import profile_dataset
from modules.visualisations import generate_visuals
from modules.observations import generate_insights
from modules.anomaliesCheck import find_anomalies
from modules.tracker import tracking_step
from modules.report import generate_report

def main():
  df = fetch_dataset("data/student_data.csv")


  # load dataset
  tracking_step('-------- Dataset loaded  Successfully--------')


  # before processing view the dataset
  print("-------  Preview of dataset ------- ")
  print(df.head())
  print()


  #analyze structure of dataset and identify what kind of data is inside each column
  profile_dataset(df)
  tracking_step('---------- Schema profiled ---------')


  # generates visuals (graphs,histogram,etc.)
  generate_visuals(df)
  tracking_step('---------  Visualizations generation Completed  ----------')


  #meaningful results from raw data 
  generate_insights(df)
  tracking_step('-------- Successfully generated Insights ---------')


  # data values from away from low and high values from given data sets are anomalies
  find_anomalies(df)
  tracking_step('---------- Anomaly detection  process completed ----------')


  #report generated after analysis
  generate_report(df)
  tracking_step('--------- Completed Report Generation Process ---------')


if __name__ == "__main__":
  main()