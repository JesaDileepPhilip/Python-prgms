def toCelicius(f):
    celicius=(f-32)*(5/9)
    return celicius
    
def toFarenheit(c):
    farenheit=((9*c)/5)+32
    return farenheit
    
    
celicius=toCelicius(32)
farenheit=toFarenheit(0)
print(celicius)
print(farenheit)