name="gummidi venkata sai ganesh"
L=0
for ch in name:
    if ch!=" ":
        L=L+1
PLI=L%3
n=int(input("Enter no of reporting teams:"))
resources=[0]*n
for i in range(n):
    resources[i]=int(input(f"Enter no of resources of team {i+1}:"))
low_demand=[]
moderate_demand=[]
high_demand=[]
invalid_requests=[]
valid=0
for i in range(n):
    if resources[i]<0:
        invalid_requests=invalid_requests+[resources[i]]
    elif resources[i]==0:
        valid = valid + 1
    elif 1<=resources[i]<=20:
         low_demand=low_demand+[resources[i]]
         valid = valid + 1
    elif 21<=resources[i]<=50:
         moderate_demand=moderate_demand+[resources[i]]
         valid = valid + 1
    elif resources[i]>50:
         high_demand=high_demand+[resources[i]]
         valid = valid + 1
print("L=",L)
print("PLI=",PLI)
if PLI==0:
    print("No of requests removes after personalization:",len(low_demand))
    low_demand=[]
elif PLI==1:
    print("No of requests removes after personalization:",len(high_demand))
    high_demand=[]
elif PLI==2:
    print("No of requests removes after personalization:",len(moderate_demand))
    moderate_demand=[]
print("The list of resources after personalization are:")
print("Low demand:",low_demand)
print("Moderate demand:",moderate_demand)
print("High demand:",high_demand)
print("Invalid requests:",invalid_requests)
print("No of valid requests:",valid)
