import csv
import numpy as np

class Functions:

    def open_file(self,file):
      

        with open(file, 'r', newline='', encoding="cp1252") as file:
            reader = csv.reader(file)
            return self.format_arr(reader)

    def format_arr(self,read):
        formatted = []
        for i in read:
            row=[]
            row.append([int(i[0]),int(i[1]),int(i[2])])
            row.append(i[3])
            row.append(i[4])
            row.append(int(i[5]))
            row.append(int(i[6])-int(i[7]))
            wc=1 if i[8] else 0
            row.append(wc)
            formatted.append(row)
        return formatted

    def check_win(self,country,row):
        home_w = row[3]    
        if country == row[1] and home_w == 1:
            return True
        elif country == row[2] and home_w==0:
            return True
        return False

    def select_country(self,arr,country):
        country_games=[]
        for i in (arr):
            if i[1] in country or i[2] in country:
                country_games.append(i)

        return country_games
    
    def find_vs(self,ch,ca,data):    #finding last n games agasint eachother
        matches = []
       
        for i in (data):
            if i[1] == ch or i[1] == ca:
                
                if i[2] == ch or i[2] == ca:
                  
                    matches.append(i)
    
          
        return matches

    def get_hist(self,data_c,c,n):   #last n games and whether thay specific game country c won 

        results = []
        for i in range(len(data_c)-n): # going through every game to see how form effects next game
        
            if self.check_win(c,data_c[i+n]):
                win=1
            else:
                win=0

            count=0
            for a in range(n):
                if self.check_win(c,data_c[(i+n)-a]):
                    count+=1
            
            results.append([win,count])
        return results
    
    def create_set(self,data,match,n): # outputs [home form - away form, head2head form, outcome of game]   [x1,x2,y]


        home_data_raw = self.select_country(data,[match[1]])
        away_data_raw = self.select_country(data,[match[2]])
        vs_data_raw = self.find_vs(match[1],match[2],data)

        home_data = self.output_result(home_data_raw,match,n)
        away_data = self.output_result(away_data_raw,match,n)
        vs_data = self.output_result(vs_data_raw,match,n)
        
        if vs_data==None:
            return None
        
        count_hva=0
        count_h2h = 0
        
        for i in range(n):
            recency = 0.8**(i)

            
            #if self.check_win(match[1],home_data[i]):
            count_hva+= self.check_r(home_data[i],match[1])*home_data[i][4]      *recency             #home_data[i][4]
                

            #if self.check_win(match[2],away_data[i]):

            count_hva+=-   self.check_r(away_data[i],match[2])* away_data[i][4]     *recency
            
            if self.check_win(match[1],vs_data[i]):
                count_h2h+=1
                
            
        
        return([[count_hva,count_h2h],match[3]])

    def check_r(self,row,country):       #finds the correct multiplier for points difference 1 if home -1 if away

        if row[1] == country:
            return 1
        else:
            return -1

    def output_result(self,data,match,n):
        format_data=[]

        
        if match not in data:
            current_row = len(data)-1
        else:
            current_row = data.index(match)

        if current_row < n:
            return None
        for i in range(n):
           format_data.append(data[(current_row-1-i)])
        return format_data

    def create_array(self,data,n):
        x=[]
        y=[]
        for i in data:
    
            result = self.create_set(data,i,n)
           
            if result != None:
        
                result[0].insert(0,1)

                x.append(result[0])
                y.append(result[1])

        self.remove_anomilies(x,y)
        return x,y

    def convert_to_matrix(self,data):
        x=  np.array(data)
        return x.astype(float)
    
    def gen_weight(self,np_x,np_y):
        weights = (np.linalg.inv(np_x.T @ np_x))@np_x.T@np_y
        return weights
        
    def create_o(self,data,row,n):
        r=self.create_set(data,row,n)
        if r ==None:
            return None
        r=r[0]
       
        r.insert(0,1)
        
        r= self.convert_to_matrix(r)
        return r
        
    def make_prediction(self,data,match,n,weights):
        x= self.create_o(data,match,n)
        try:
            prediction = weights @ x
            prediction_i= 1 if prediction>0.5 else 0
            return prediction_i
        except ValueError:
            return(404)
        
    def create_cutoff(self,data,year):
        new_arr=[]
        for i in data:
            if year<= i[0][0]:
                new_arr.append(i)
        return new_arr

    def calc_sigma(self,data):       #variance = sum(xi -mean)^2/(n-1)
        total=0
        for i in data:
            total +=i
        mean = total/len(data)
        sum=0
        for i in data:
            sum+= (i-mean)**2

        variance=sum/(len(data)-1)
        return (variance**0.5),mean # sigma, mean

    def return_data(self,data,sigma,mean):
        anomilies=[]
        for i in data:

            if i > mean + 3*sigma or i < mean - 3*sigma:
                anomilies.append(data.index(i))
                
            
        
        return anomilies
    
        return new_data
    
    def remove_anomilies(self,x,y):
        datasets=[[],[]] 

    
        for i in x:
            datasets[0].append(i[1])
            datasets[1].append(i[2])            #future proof with range not just 0,1
            anomilies=[]
        for i in datasets:
            sigma,mean = self.calc_sigma(i)

            anomilies += self.return_data(i,sigma,mean)

     
        for i in sorted((anomilies), reverse= True):
            x.pop(i)
            y.pop(i)
    
        
        return x,y

    #flask functions
    def generate_teams(self,data):
        teams=[]
        for i in data:
            if i[1] not in teams:
                teams.append(i[1])

        
            if i[2] not in teams:
                teams.append(i[2])

        return teams     
 
    def convert_inp(self,inputs):       #format [date,home,away]
       
        date = input[0].split('-')
        for i in range(3):
            date[i] = int(date[i])
        return [date,input[1],input[2]]
    
        
   
        
