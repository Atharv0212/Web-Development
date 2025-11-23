This project is created by Atharv Khare 2025132.
This metro simluator is trying to replicate the actual performing of DMRC lines that include:
Red line
Yellow line
Magenta line
BLue line
An Assumption made in this code is that the metros are already divided on whole route,
i.e. they are already at an interval of 4 minutes and half of them are not operative until peak hours. 
Metros do stop and get loaded to nearest dock stations so, they have stopped and start at 6:00 at an interval of 8 minutes, instead of starting at only the end and starting points.
The metro data is stored in metro_data.txt file. The data for approx time between stations may not be exactly coinciding the dmrc website. But, to compensate for that, I have included complex data i.e. time period varies between 1-5 minutes.
Due to the sum of time periods being a multiple of 16(for blueline a and +8 for blueline b), 8 and 4 minutes (for other lines), the train coming from both directions at a particular station are simitrical based on time and thus take same time to reach from both sides to the station.
The code will ask you for the line you are currently on, and station.
It will show you the time for next metro to reach, (for blue, both vaishalli and noida will show.)
Then, it will ask you for destination line and station, and will provide you with the shortest route, least time and fare, and the interchange station you will have to take in order to reach there.
It will then provide you with the fare.
Interchange time is assumed to be 5 minutes.
The metro service will surely deliver you to required station if you are within the metro, even after 11 pm.