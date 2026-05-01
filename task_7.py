'''
Task 7: Flatten Nested JSON
Input Dataset
{
 "user": {
   "id": 1,
   "profile": {
     "name": "John",
     "address": {
       "city": "NY"
     }
   }
 }
}

Requirements
Flatten keys using dot notation

Expected Output
{
 "user.id": 1,
 "user.profile.name": "John",
 "user.profile.address.city": "NY"
}


'''

data = {
 "user": {
   "id": 1,
   "profile": {
     "name": "John",
     "address": {
       "city": "NY"
     }
   }
 }
}


output = {}
new ={}

for x, obj in data.items():
    # print(x)
    # output[x]=""

    # for y,obj in data.items():
    #     # print(y+':',obj[y])
    #     print()
    #     output[y] = obj
    for z, obj in data[x].items():
        print("----",z)
        if type(data[x][z]) != dict:
            output.update({x+'.'+z:obj})
        if type(data[x][z]) != int:
            print()
            for y,obj in data[x][z].items():

                print("00----",y)
                if type(data[x][z][y]) != dict:
                    output.update({x+'.'+z+'.'+y:obj})
                else:
                    for i in obj.keys():
                        print(i)
                        output.update({x+'.'+z+'.'+y+'.'+i:obj[i]})

                    


# final_dict = output[0]


   


# print(data)
print(output)
# print(new)
# print(final_dict)

# print(output['user.profile'].items())