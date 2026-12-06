# A progarm that reads through the dam levels in Cape Town from the year 2000
# Sesona Mnguni
# 29 November 2026


def calc(num):
    total = 0.0
    count = 0
    min_value = None
    max_value = None
    dict_year = {}
    dict_total = {}
    avg = {}
    
    f = open("Dam_Levels_from_2000.csv","r")
    f.readline() 
    
    for cols in f:
        try:
            cols = cols.strip().split(",")
            level = float(cols[num])
            year = cols[0].split("-")
            year = "20" + year[-1]
            count += 1 
            total += level
            
            if year not in dict_year:
                dict_year[year] = level
                dict_total[year] = 1
            else:
                dict_year[year] += level
                dict_total[year] += 1
        
            if min_value is None or level < min_value:
                min_value = level
            if max_value is None or level > max_value:
                max_value = level
        except ValueError: 
            continue
        
    f.close()  
    
    for key in dict_year:
        avg[key] = dict_year[key]/ dict_total[key]
        
    low_year = None
    high_year = None
    low = 0
    high = 0
    for time in avg:
        if avg[time] < low or low_year == None:
            low_year = time
            low = avg[time]
        if avg[time] > high or high_year == None:
            high_year = time
            high = avg[time]
            
    return high_year,low_year,high,low,count,min_value,max_value,total,avg

            
def output(high_year,low_year,high,low,count,min_value,max_value,total,choice,avg):
    print("---- Summary Report for " + choice.upper() + " ----")
    
    for key in avg:
        print("The average dam water level for", key, "is",round(avg[key],2),"%")
        
    print(high_year+" had the highest rainfall with", round(high,2),"%")
    print(low_year +" had the lowest rainfall with", round(low,2),"%")    
    print("Total rows read:", count)
    print("The minimum value is:", round(min_value,2),"%")
    print("The maximum value is:",round(max_value,2),"%")
    print("The average is:",round(total/count,2),"%")

def main():
    dams = {"wemmershoek":3,"steenbras_lower":7,"steenbras_upper":11,"voelvlei":15,"theewaterskloof":47,"berg_river":51} 
    
    choice = input("What dam do you wish enquire about?:\nWemmershoek,Steenbras_Lower,Steenbras_Upper,Voelvlei,Theewaterskloof,Berg_River\npress q to quit\n").strip().lower()
    if choice == "q":
        print("Have a great rest of your day :)")    
    
    while choice != "q":
        if choice not in dams:
            print("This dam is not in the Western Cape.")
        else:
            high_year,low_year,high,low,count,min_value,max_value,total,avg = calc(dams[choice])
            output(high_year,low_year,high,low,count,min_value,max_value,total,choice,avg)
            
        compare = input("Would you like to compare all the dams?\n").strip().lower()
        if compare == "yes":
            for keys in dams:
                high_year,low_year,high,low,count,min_value,max_value,total,avg = calc(dams[keys])
                output(high_year,low_year,high,low,count,min_value,max_value,total,keys,avg)
            
        choice = input("What dam do you wish enquire about?:\nWemmershoek,Steenbras_Lower,Steenbras_Upper,Voelvlei,Theewaterskloof,Berg_River\npress q to quit\n").strip().lower()
        if choice == "q":
            print("Have a great rest of your day :)")
            
        
if __name__ == "__main__":
    main()
        

    


                                                                                                                                                                                          