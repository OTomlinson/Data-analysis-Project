from functions import *

import numpy as np

# input  = home team away team --- n games to use ---



functions=Functions()
data =(functions.open_file('data_analysis\Format_report.csv'))



if True:
    #data = functions.create_cutoff(data,1940)
    x,y = functions.create_array(data,4)
    x,y= functions.convert_to_matrix(x),functions.convert_to_matrix(y)

    weight = functions.gen_weight(x,y)
    print(weight)





if True:
    count=0

    for i in range(100):
        input = (data[-i-1])
        prediction_i = functions.make_prediction(data,input,4,weight)

        if prediction_i == data[-i-1][3]:
        
            count+=1

    print(count)
    