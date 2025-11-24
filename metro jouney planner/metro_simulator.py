#functions
def shortestRouteInterchanges(startline,endline):
    '''
    return interchange list if shortest route / shortest time is required
    '''
    interlst = []
    if endline == 'red':
        if startline == 'bluea' or startline == 'blueb':
            interlst.append("Rajiv Chowk")
            interlst.append("Kashmere Gate")
        if startline == 'magenta':
            if stationindex <3:
                interlst.extend(["Janakpuri West","Rajiv Chowk",'Kashmere Gate'])
            elif stationindex >20:
                interlst.extend(["Botanical Garden","Rajiv Chowk",'Kashmere Gate'])
            else:
                    interlst.extend(["Hauz Khas","Kashmere Gate"])
        if startline == 'yellow':
            interlst.append("Kashmere Gate")
    if endline == 'yellow':
        if finalstsindex < 16:
            if startline == 'bluea' or startline == 'blueb':
                interlst.append("Rajiv Chowk")
            if startline == 'magenta':
                if stationindex <3:
                    interlst.extend(["Janakpuri West","Rajiv Chowk"])
                elif stationindex >20:
                    interlst.extend(["Botanical Garden","Rajiv Chowk"])
                else: 
                    interlst.append("Hauz Khas")
        if finalstsindex > 25:
            if startline == 'magenta':
                interlst.append("Hauz Khas")
            if startline == 'bluea':
                if stationindex > 39:
                    interlst.extend(["Botanical Garden","Hauz Khas"])
                if stationindex <18:
                    interlst.extend(["Janakpuri West","Hauz Khas"])
        else:
            if startline == 'magneta':
                interlst.append("Hauz Khas")
            if startline == 'bluea' or startline == 'blueb':
                interlst.append("Rajiv Chowk")
        if startline == 'red':
            interlst.append("Kashmere Gate")
    if endline =='bluea':
        if startline == 'yellow':
            interlst.append('Rajiv Chowk')
        if startline == 'red':
            interlst.extend(["Kashmere Gate","Rajiv Chowk"])
        if startline == 'blueb':
            if finalstsindex >= 33:
                interlst.append('Yamuna Bank')
        if startline == 'magenta':
            if findindex('magenta',toreachstation) <= 18 and findindex('magenta',toreachstation) >= 5:
                interlst.extend(["Hauz Khas","Rajiv Chowk"])
            else:
                if findindex('magenta',toreachstation) > 18:
                    interlst.extend(["Botanical Garden","Yamuna Bank"])
                else:
                    interlst.append("Janakpuri West")
    if endline == 'blueb':
        if startline == 'yellow':
            interlst.append('Rajiv Chowk')
        if startline == 'red':
            interlst.extend(["Kashmere Gate","Rajiv Chowk"])
        if startline == 'bluea':
            if finalstsindex >= 33:
                interlst.append('Yamuna Bank')
        if startline == 'magenta':
            if findindex('magenta',toreachstation) <= 18 and findindex('magenta',toreachstation) >= 5:
                interlst.extend(["Hauz Khas","Rajiv Chowk"])
            else:
                if findindex('magenta',toreachstation) > 18:
                    interlst.extend(["Botanical Garden","Yamuna Bank"])
                else:
                    interlst.append("Janakpuri West")
    if endline == 'magenta':
        if startline == 'red':
            if findindex('magenta',toreachstation) <= 5:
                interlst.extend(["Kashmere Gate","Rajiv Chowk","Janakpuri West"])
            else:
                interlst.extend(["Kashmere Gate","Hauz Khas"])
        if startline == 'yellow':
            interlst.append("Hauz Khas")
        if startline == 'bluea':
            if findindex('bluea',toreachstation) <= 34 and findindex('bluea',toreachstation) >= 20:
                interlst.extend(["Rajiv Chowk","Hauz Khas"])
            else:
                if findindex('bluea',toreachstation) > 34:
                    interlst.append("Botanical Garden")
                else:
                    interlst.append("Janakpuri West")
        if startline == 'blueb':
            if findindex('blueb',toreachstation) <= 34 and findindex('blueb',toreachstation) >= 20:
                interlst.extend(["Rajiv Chowk","Hauz Khas"])
            else:
                if findindex('blueb',toreachstation) > 34:
                    interlst.extend(["Yamuna Bank","Botanical Garden"])
                else:
                    interlst.append("Janakpuri West")
    return interlst

def minimuminterchange(startline,endline):
    '''
    return a list of interchanges if minimum interchnage is the only condition.
    '''
    newlst = []
    if endline == 'red':
        if startline == 'yellow':
            newlst.append("Kashmere Gate")
        if startline == 'magenta':
            newlst.extend(["Hauz Khas","Kashmere Gate"])
        if startline == 'bluea' or startline == 'blueb':
            newlst.extend(['Rajiv Chowk',"Kashmere Gate"])
    
    if endline == 'yellow':
        if startline == 'red':
            newlst.append("Kashmere Gate")
        if startline == 'magenta':
            newlst.append("Hauz Khas")
        if startline == 'bluea' or startline == 'blueb':
            newlst.append('Rajiv Chowk') 
    
    if endline == 'magenta':
        if startline == 'red':
            newlst.extend(["Kashmere Gate","Hauz Khas"])
        if startline == 'yellow':
            newlst.append("Hauz Khas")
        if startline == 'bluea' or startline == 'blueb':
            if finalstsindex < 25:
                newlst.append("Janakpuri West")
            else:
                newlst.append("Botanical Garden")
    
    if endline == 'bluea':
        if startline == 'red':
            newlst.extend("Kashmere Gate","Rajiv Chowk")
        if startline == 'yellow':
            newlst.append("Rajiv Chowk")
        if startline == 'blueb':
            if stationindex > 33:
                newlst.append("Yamuna Bank")
        if startline == 'magenta':
            if stationindex > 25:
                newlst.append("Botanical Garden")
            else:
                newlst.append("Janakpuri West")
    
    if endline == 'blueb':
        if startline == 'red':
            newlst.extend("Kashmere Gate","Rajiv Chowk")
        if startline == 'yellow':
            newlst.append("Rajiv Chowk")
        if startline == 'bluea':
            if stationindex > 33:
                newlst.append("Yamuna Bank")
        if startline == 'magenta':
            if stationindex > 25:
                newlst.append("Botanical Garden","Yamuna Bank")
            else:
                newlst.append("Janakpuri West")
    return newlst

def farecalc():
    '''
    Returns the amount of fare for a particular route.
    '''
    x = newtime - timern
    if x < 11:
        fare = 20
    else:
        p = x - 10
        fare = 5*p*0.5
    return fare
    

def peakhours():
    '''
    Checks if the time right now is peak hours or not, and thus return decreased time.
    '''
    if newtime >= 480 and newtime <=600:
        return 4
    elif newtime >= 1020 and newtime<= 1140:
        return 4
    else:
        return 8
    

def samelinetime(e,f,l):
    '''
    returns time taken between two stations on the same line.
    '''
    dictliness = dictalllines[f"{l}line"]
    linelist =dictliness["Approx_time_btw_stations"]
    if e < f:
        return(sum(linelist[e+1:f+1]))
    else:
        return(sum(linelist[f+1:e+1]))
    

def findindex(l,sts):
    '''
    finds index corresponding to the line
    '''
    dictl = f"{l}line"
    try:
        if dictl in dictalllines:
            dict2 = dictalllines[dictl]
            slist = dict2.get(f"{l}_line_stations")
            try:
                x = slist.index(sts)
                return x
            except:
                print("Station not found")
                
    except:
        print("Line not found") 

def lineStationCheck(l,sts):
    '''
    code checks if the station and line exists and also return the index of the station
    '''
    try:
        station_list = dictalllines[f"{l}line"].get(f"{l}_line_stations")
    except:
        print("Line not found")
        exit()
    try:
        x = station_list.index(sts)
    except:
        print("station not found")
        exit()
    
    return x
    

def incomingMetro(lst,sts):
    '''
    returns the delay the metro makes to reach a particular platform, can manage also for blue line.
    '''
    n = sum(lst[:sts+1]) 
    if lst == (8,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,2,2,2,3,2,2,2,2,2,2,2,2,2,2,2,3,2,2,3,2,2):
        x = n%(peakhours()*2)
        name = 'a'
        return x , name
    if lst == (0,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,2,2,2,3,2,2,2,2,2,2,2,2):
        x = n%(peakhours()*2)
        name = 'b'
    else:  
        x = n%peakhours()
        name = None
    return x , name


with open("metro_data.txt",'r') as f:
    lst = f.readlines()

#Extracting Data to metro_data and converting to respective lines dictonary
redstations = tuple(lst[2][:-1].split(","))
redtime = tuple(map(int,lst[4][1:-2].split(",")))
yellowstations = tuple(lst[7][:-1].split(","))
yellowtime = tuple(map(int,lst[9][1:-2].split(",")))
magentastations = tuple(lst[12][:-1].split(","))
magentatime = tuple(map(int,lst[14][1:-2].split(",")))
blueastations = tuple(lst[17][:-1].split(","))
blueatime = tuple(map(int,lst[19][1:-2].split(",")))
bluebstations = tuple(lst[22][:-1].split(","))
bluebtime = tuple(map(int,lst[24][1:-2].split(",")))


interchange = {}
lst1 = list(lst[26].split(","))
for i in lst1:
    a,b = i[:-1].split("(")
    c,d,z = b.split(";")
    interchange[a] = (c,d,z)

dictred = {}
dictred[lst[1][:-1]] = redstations
dictred[lst[3][:-1]] = redtime

dictyellow = {}
dictyellow[lst[6][:-1]] = yellowstations
dictyellow[lst[8][:-1]] = yellowtime

dictmagenta = {}
dictmagenta[lst[11][:-1]] = magentastations
dictmagenta[lst[13][:-1]] = magentatime

dictbluea = {}
dictbluea[lst[16][:-1]] = blueastations
dictbluea[lst[18][:-1]] = blueatime

dictblueb = {}
dictblueb[lst[21][:-1]] = bluebstations
dictblueb[lst[23][:-1]] = bluebtime

dictalllines = {}
dictalllines[lst[0][:-1]] = dictred
dictalllines[lst[5][:-1]] = dictyellow
dictalllines[lst[10][:-1]] = dictmagenta
dictalllines[lst[15][:-1]] = dictbluea
dictalllines[lst[20][:-1]] = dictblueb


#inputing and finding index of station
line = input("Enter line: ").strip().lower()
station = input("Enter station name: ").strip().title()
stationindex = lineStationCheck(line,station)

#inputting time right now
timernhr,timernmin = map(int,input("Please enter the time Right now(in 24hr clock): (HH:MM) => ").split(":"))
timefine = False
while timefine == False:      #checking if time format is fine
    if type(timernhr) != int or type(timernmin) != int:
        print("Please input correct time format")
        timernhr,timernmin = map(int,input("Please enter the time Right now(in 24hr clock): (HH:MM) => ").split(":"))
        timefine = False
    if timernhr > 24 or timernhr <0:  
        print("Please input correct time format")
        timernhr,timernmin = map(int,input("Please enter the time Right now(in 24hr clock): (HH:MM) => ").split(":"))
        timefine = False
    if timernmin > 60 or timernmin <0:
        print("Please input correct time format")
        timernhr,timernmin = map(int,input("Please enter the time Right now(in 24hr clock): (HH:MM) => ").split(":"))
        timefine = False
    else:
        timefine = True
timern = timernhr*60 + timernmin
newtime = timern

#to check if the time is within service range
if newtime < 360:
    print("Sorry, the sevice is not available please return at 6'o clock")
    exit()
if newtime >= 1380:
    print("Sorry, the sevice is not available please return at 6'o clock (morning)")
    exit()

#outputting when the metro will reach
n = (timern - 360)%peakhours()
delay,bluetype = incomingMetro(dictalllines[f"{line}line"]["Approx_time_btw_stations"],stationindex)
if bluetype == 'a':  #fixture if line is blueb
    if delay>=n:
        j = delay-n
        print(f"Metro to Noida Electronic City and to Dwarka Sector 21 will reach in {j} minutes")
        if findindex(line,station) < 33: #to check which side of yamuna user is on
            if j <= peakhours():
                print(f"Metro to Dwarka Sector 21 and to Vaishalli will reach in {j+peakhours()} minutes")
            else:
                print(f"Metro to Dwarka Sector 21 and to Vaishalli will reach in {j-peakhours()} minutes")
    else:
        j = peakhours()+delay -n
        print(f"Metro to Noida Electronic City and to Dwarka Sector 21 will reach in {j} min")
        if findindex(line,station) < 33:
            if j <= peakhours():
                print(f"Metro to Dwarka Sector 21 and to Vaishalli will reach in {j+peakhours()} min")
            else:
                print(f"Metro to Dwarka Sector 21 and to Vaishalli will reach in {j-peakhours()} min")
if bluetype == 'b':
    if delay>=n:    #fixture if line is blueb
        j = delay-n
        print(f"Metro to Vaishalli and to Dwarka Sector 21 will reach in {j} min")
        if findindex(line,station) < 33:
            if j <= peakhours():
                print(f"Metro to Dwarka Sector 21 and to Noida Electronic City will reach in {j+peakhours()} min")
            else:
                print(f"Metro to Dwarka Sector 21 and to Noida Electronic City will reach in {j-peakhours()} min")
    else:
        j = peakhours()+delay -n
        print(f"Metro to Dwarka Sector 21 and to Vaishalli will reach in {j} min")
        if findindex(line,station) < 33:      #to check which side of yamuna user is on
            if j <= peakhours():
                print(f"Metro to Dwarka Sector 21 and to Noida Electronic City will reach in {j+peakhours()} min")
            else:
                print(f"Metro to Dwarka Sector 21 and to Noida Electronic City will reach in {j-peakhours()} min")
if bluetype == None:
    if delay>=n:
        j = delay-n
        print(f"Metro going in both directions will reach in {j} min")
    else:
        j = peakhours()+delay -n
        print(f"Metro going in both directions will reach in {j} min")

#asking user to continue
cont = input("Do you want to go somewhere? I can help you. (Y/N): ")
if cont == 'N':
    exit()

#search destination
toreachline = input("Enter Destination line: ").strip().lower()
toreachstation = input("Enter Destination: ").strip().title()
finalstsindex = lineStationCheck(toreachline,toreachstation)

#asking if they want shortest route or least interchange route
r = input("Which route do you want? (S: Shortest Route M: Minimum Interchange)")
if r == 'S':
    interlst = shortestRouteInterchanges(line,toreachline)
elif r == 'M':
    interlst = minimuminterchange(line,toreachline)

#to get time for no interchange
if len(interlst) == 0:
    time = samelinetime(stationindex,finalstsindex,line)
    timehr = time//60
    timemin = time%60
    if timernmin+timemin+j < 10:
        print(f"You will reach your destination by {timernhr+timehr}:0{timernmin+timemin+j}")
    else:
        print(f"You will reach your destination by {timernhr+timehr}:{timernmin+timemin+j}")
    print("You don't have to change lines")

else:
    if len(interlst) == 1:    #to get time for 1 interchange
        g = samelinetime(findindex(line,station),findindex(line,interlst[0]),line)
        newtime = timern + g
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        dict4 = dictalllines[f"{toreachline}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{toreachline}line"]["Approx_time_btw_stations"],findindex(toreachline,toreachstation))
        if delay>=n:
            j = delay-n                #if we reach and interchange, before next metro comes, 
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5                  #if we reach and interchange, and the train leaves,
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(toreachline,interlst[0]),findindex(toreachline,toreachstation),toreachline)
        newtime += o
        if len(str(newtime%60)) == 1:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"You shall reach your destination by {newtime//60}:0{newtime%60}")
        else:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"You shall reach your destination by {newtime//60}:{newtime%60}")
    
    if len(interlst) == 2:    #to get time for 2 interchange
        
        g = samelinetime(findindex(line,station),findindex(line,interlst[0]),line)
        newtime = timern + g
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        lst5 = list(interchange[interlst[0]])
        lst5.remove(line)
        if line == 'bluea' and interlst[0] != 'Yamuna Bank':
            lst5.remove('blueb')
        if line == 'blueb' and interlst[0] != 'Yamuna Bank':
            lst5.remove('bluea')
        inter2 =lst5[0]
        dict4 = dictalllines[f"{inter2}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{inter2}line"]["Approx_time_btw_stations"],findindex(lst5[0],interlst[0]))
        if delay>=n:
            j = delay-n
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(inter2,interlst[0]),findindex(inter2,interlst[1]),inter2)
        newtime += o
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        lst5 = list(interchange[interlst[1]])   
        lst5.remove(inter2)      
        inter2 =lst5[0]                
        dict4 = dictalllines[f"{toreachline}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{toreachline}line"]["Approx_time_btw_stations"],findindex(toreachline,interlst[1]))
        if delay>=n:
            j = delay-n
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(toreachline,interlst[1]),findindex(toreachline,toreachstation),toreachline)
        newtime += o
        if len(str(newtime%60)) == 1:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"Then interchange at {interlst[1]}")
            print(f"{newtime//60}:0{newtime%60}")
        else:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"Then interchange at {interlst[1]}")
            print(f"You shall reach your destination by {newtime//60}:{newtime%60}")
    
    #to get time for 3 interchange
    if len(interlst) == 3:    
        
        g = samelinetime(findindex(line,station),findindex(line,interlst[0]),line)
        newtime = timern + g
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        lst5 = list(interchange[interlst[0]])
        lst5.remove(line)
        if line == 'bluea' and interlst[0] != 'Yamuna Bank':
            lst5.remove('blueb')
        if line == 'blueb' and interlst[0] != 'Yamuna Bank':
            lst5.remove('bluea')
        inter2 =lst5[0]
        dict4 = dictalllines[f"{inter2}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{inter2}line"]["Approx_time_btw_stations"],findindex(lst5[0],interlst[0]))
        if delay>=n:
            j = delay-n
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(inter2,interlst[0]),findindex(inter2,interlst[1]),inter2)
        newtime += o
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        lst5 = list(interchange[interlst[1]])   
        lst5.remove(inter2)      
        inter2 =lst5[0]                
        dict4 = dictalllines[f"{inter2}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{inter2}line"]["Approx_time_btw_stations"],findindex(toreachline,interlst[2]))
        if delay>=n:
            j = delay-n
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(inter2,interlst[1]),findindex(inter2,interlst[2]),inter2)
        newtime += o
        if newtime > 1380:
            print("Sorry, with the time you plan to depart, you cannot reach your destination as metro service stops at 23:00")
            exit()
        n = (newtime - 360)%peakhours()
        lst5 = list(interchange[interlst[2]])   
        lst5.remove(inter2)      
        inter2 =lst5[0]                
        dict4 = dictalllines[f"{toreachline}line"]
        delay,bluetype = incomingMetro(dictalllines[f"{toreachline}line"]["Approx_time_btw_stations"],findindex(toreachline,interlst[2]))
        if delay>=n:
            j = delay-n
        else:
            j = peakhours()+delay -n
        if j >= 5:
            excess = j-5
        else: 
            excess = peakhours()+j-5
        newtime += excess
        o = samelinetime(findindex(toreachline,interlst[2]),findindex(toreachline,toreachstation),toreachline)
        newtime += o
        if len(str(newtime%60)) == 1:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"Then interchange at {interlst[1]}")
            print(f"Then interchange at {interlst[2]}")
            print(f"You shall reach your destination by {newtime//60}:0{newtime%60}")
        else:
            print(f"You will have to interchange at {interlst[0]}")
            print(f"Then interchange at {interlst[1]}")
            print(f"Then interchange at {interlst[2]}")
            print(f"You shall reach your destination by {newtime//60}:{newtime%60}")

#final total fare
print(f"The Total fare for the journey will be ₹{farecalc()}")  
