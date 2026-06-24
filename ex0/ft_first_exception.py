def input_temperature(temp_str : str) -> int:
  try :
    converted = int(temp_str)
  except Exception as e :
    return None
  return converted
  
def test_temperature() -> None:
  print("=== Garden Temperature==")
  valid_inp = '25'
  invalid_inp = 'abc'

  test1 = input_temperature(valid_inp)
  if test1 != None :
    print('ok')
  else :
    print('pas ok')
  test2 = input_temperature(invalid_inp)
  if test2 != None :
    print('ok')
  else :
    print('pas ok')
