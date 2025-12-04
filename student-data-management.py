import pandas as pd
s=pd.DataFrame(columns=["Roll","Name","Course","Marks")

def add():
global s
try:r=int(input("Roll: "))
except:print("❌");return
if r in s.Roll.values:print("Exists");return
n,c=input("Name: "),input("Course: ")
try: m=float(input("Marks: "))
except:print("❌");return
s = pd.concat([s, pd.DataFrame([[r, n, c, m]], columns=s.columns)], ignore_index=True)

print("Added")
def show(): print(s.to_string(index=False) if not s.empty else "No data")
def delete():
global s
try:r=int(input("Roll: "))

except:print("❌");return
s=s[s.Roll!=r].reset_index(drop=True);print("Deleted")
def update():
global s
try:r=int(input("Roll: "))
except:print("❌");return
if r not in s.Roll.values:print("Not found");return
i=s.index[s.Roll==r][0]
n=input(f"Name({s.at[i,'Name']}): ")or s.at[i,'Name']
c=input(f"Course({s.at[i,'Course']}): ")or s.at[i,'Course']

m=input(f" Marks({s.at[i,'Marks']}):")
s.loc[i]=[r,n,c,float(m) if m else s.at[i,'Marks']]
print("Updated")
while True:
ch=input("1.Add 2.Show 3.Del 4.Upd 5.Exit: ")
if ch=="1":add()
elif ch=="2":show() elif ch=="3":delete() elif ch=="4":update() elif ch=="5":	break else:print("❌")
