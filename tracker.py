from datetime import datetime

def tracking_step(step_name):
  print('Logging Details are as Follows : ')

  # logging details at every step , at every action
  with open('analysis_log.txt','a') as f:
    time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    f.write(f'{time}  :  {step_name}\n')