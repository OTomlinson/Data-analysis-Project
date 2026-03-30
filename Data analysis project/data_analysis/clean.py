import csv

#date	home_team	away_team	home_score	away_score	competition	stadium	city	country	neutral	world_cup


games=[]
count=0
with open('results.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    
    for row in reader:
        if count==0:
            count+=1
        else:
                
            games.append(row)




def select_country(arr,country):
    country_games=[]
    for i in arr:
        if i[1]==country or i[2]==country:
            country_games.append(i)

    return country_games

def format_date(date):
    split= date.split('-')
    for i in range(3):
        split[i]=int(split[i])
    return split

    return 
def check_date(d1,d2):
    pass
    



def calc_streak(arr,date):
    start = format_date(date)
    for i in reversed(arr):
        pass

   


header = ['date', 'home' ,'away', 'homewin', 'comp']
new_array=[]
for i in games:
    match=[]
    date= format_date(i[0])
    match.append(date[0])
    match.append(date[1])
    match.append(date[2])
    match.append(i[1])
    match.append(i[2])
    if i[3]>i[4]:
        match.append(1)
    elif i[3]==i[4]:
        match.append(-1)
    else:
        match.append(0)
    match.append(i[3])
    match.append(i[4])
    match.append(i[-1])
    match.append(i[5])
    new_array.append(match)





with open("Format_report.csv", "w", newline="") as f:
    writer = csv.writer(f)
  
    writer.writerows(new_array)