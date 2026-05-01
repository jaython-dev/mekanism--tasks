'''
Task 4: Deduplication
Input Dataset
data = [1,2,3,2,4,5,1,6,3,7,8,5]

Requirements
Return:
Unique elements (order preserved)
Count of duplicates removed

Expected Output
{
 "unique": [1,2,3,4,5,6,7,8],
 "duplicates_removed": 4
}
'''

data = [1,2,3,2,4,5,1,6,3,7,8,5]
clean_data = []
dup_count=0

output={}


for d in data:
    if d in clean_data:
        dup_count += 1
        pass
    else:
        clean_data.append(d)

print(data)
print(clean_data)
print(dup_count)

output["unique"]=clean_data
output["duplicates_removed"]=dup_count

print(output)

