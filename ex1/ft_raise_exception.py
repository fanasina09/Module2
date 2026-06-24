def input_temperature(temp_str : str) -> int:
  try :
    converted = int(temp_str)
    if (converted >= 0 and converted <= 40):
      return converted
    elif (converted > 40):
      print(f"Caught input_temperature error:"
            f"{converted} is too hot for plants (max 40°C)")
    elif (converted < 0):
      print(f"Caught input_temperature error: "
            f"{converted} is too cold for plants (min 0°C)")
  except Exception as e :
    return None
    
def test_temperature() -> None:
  print("=== Garden Temperature Check ===")
  valid_inp = '30'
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
