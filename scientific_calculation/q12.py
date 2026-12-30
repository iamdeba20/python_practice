sensor={
    "s1":[1,2,3,4],
    "s2":[2,3,4,5],
    "s3":[4,5,6,7]
}

average={sensor:sum(value)/len(sensor)
         for sensor,value in sensor.items()}
print(average)