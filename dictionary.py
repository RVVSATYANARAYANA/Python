'''d={}  #empty dictionary
print(d)
print(type(d))'''




'''d={1:"hi","a":123,100:32.4}    #dictionary with values
print(d)
print(d[1])
print(d['a'])
print(d[100])'''




'''d={1:'hi','a':123,100:32.4}
print(d.get(100))
print(d)'''




'''d={1:'hi','a':123,100:32.4}
for i in d:
    print(i,":",d[i])'''


#modifying and deleting dictionary
#only values in dictionary can be changed and keys cannot be modified.




d={1:'hi','a':123,100:32.4}         #replacing the values in dictionary
d[1]=1000
print(d)
print(d[1])



'''d={1:'hi','a':123,100:32.4}        #adding elements to a dictionary
d[2]="python"
print(d)'''


'''d={1:'hi','a':123,100:32.4}          #deleting elements in a dictionary. 
del d[1]
print(d)'''



'''dict1={"name":"mike","salary":8000}
temp = dict1.get("age")
print(temp)'''



#we are using get method to access the value of a key

'''d={1:"hi","a":123,100:32.4}       #updating the dictionary and changing the values for the keys
d.update({1:"satya",2:"chitti"})
print(d)
print(d.get(100))#to get the value using keys'''




'''d={1:'hi','a':123,100:32.4}         #copy is used to copy the dictionary and use it any  where like creating a new dictionary
d1=d.copy()
print(d1)'''



'''d={1:'hi','a':123,100:32.4}           #pop is used to remove a specific key and its value from a dictionary
d.pop("a")
print(d)'''




'''d={1:'hi','a':123,100:32.4}               #popitem is used to permanently remove the last element of a dictionary
d.popitem()
print(d)'''


'''d={1:'hi','a':123,100:32.4}                 #clear is used to clear the all elements inside the dictionary and an empty dictionary will be printed
d.clear()
print(d)'''




'''d={1:'hi','a':123,100:32.4}                 #keys is used to print the all keys inside a dictionary
print(d.keys())




d={1:'hi','a':123,100:32.4}                 #values is used to print the all values inside a dictionary
print(d.values())




d={1:'hi','a':123,100:32.4}                 #items is used to print the all elements inside a dictionary
print(d.items())'''




'''d={1:'hi','a':123,100:32.4}                 #values is used to print the all values inside a dictionary
print(d.values())'''





'''d={"a","d","c","d"}                          #it creates a new dictionary with keys from sequence and values set to value
d=dict.fromkeys (d,10)
print(d)'''


'''d={1:'hi','a':123,100:32.4}            #this method gives the value of the key
print(d.setdefault("a"))
print(d.setdefault("b"))
print(d)
print(d.setdefault("c",200))
print(d)'''


'''pythontutor 




copy()
pop()
popitem()
clear()
keys()
fromkeys()
setdefault()
items()

'''























