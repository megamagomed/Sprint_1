time = '1h 45m,360s,25m,30m 120s,2h 60s'
time_without_spaces = time.replace(" ", ",")
time_list = time_without_spaces.split(",")
minutes = 0
for i in time_list:
    if "m" in i:
        minutes += int(i[:-1])
    if "s" in i:
        minutes += int(i[:-1])//60
    if "h" in i:
        minutes += int(i[:-1])*60
print(minutes)