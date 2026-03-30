

from data_analysis.functions import *

from flask import Flask, render_template, request
from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)



#startup functions



functions_data=Functions()


#filters 

numb_of_matches = 5

data =(functions_data.open_file('data_analysis\Format_report.csv'))
teams = functions_data.generate_teams(data)
x,y = functions_data.create_array(data,numb_of_matches)
x,y= functions_data.convert_to_matrix(x),functions_data.convert_to_matrix(y)

startup_weights = functions_data.gen_weight(x,y)
#maybe add functions.create_cutoff(self,data,year)




# 🔹 2. ROUTES (runs every request)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    selected_home = None
    selected_away = None
    selected_date = None
    text=None
    prediction=None

    if request.method == 'POST':
        selected_home = request.form.get('home_team')
        selected_away = request.form.get('away_team')
        selected_date = request.form.get('match_date')
        
        format_date=[]
        for i in (selected_date.split('-')):
            format_date.append(i)

        prediction = functions_data.make_prediction(data,[format_date,selected_home,selected_away,'Unkown'],numb_of_matches,startup_weights)
        winner = selected_home if prediction == 1 else selected_away

        
        # Example logic
        result = f"{winner} will win this match"
        text = f"{selected_home} Vs {selected_away} on {selected_date}"

    

    return render_template(
        'index.html',
        teams=teams,
        result=result,
        selected_home=selected_home,
        selected_away=selected_away,
        selected_date=selected_date,
        text=text
        
    )
        


# 🔹 3. RUN APP

if __name__ == '__main__':
    app.run(debug=True)