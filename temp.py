import sys

if len(sys.argv)==2:
  script_name=sys.argv[0]
  temp=float(sys.argv[1])
else:
  script_name=sys.argv[0]
  temp=100

print(f"script name: {script_name}\nTemp: {temp}\n\n")

if temp < 15:
    print("Status: Cold")
elif 15 <= temp <= 30:
    print("Status: Normal")
else:
    print("Status: Hot")
