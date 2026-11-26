def main():
    print_squares(3)
    print(crafting(ops))
    c = {"name": "Samson", "surname": "Salako"}
    for x in c:
        print(x)
    
    
def print_squares(size):
        for i in range(size):
            print("#" * size)
            
ops = {"name": "Linux", "distro": "Ubuntu"}
def crafting(ops):
    return f"""
    ======   REPORT ======
    {ops["name"]}
    {ops['distro']}
    ===========================
"""

students = {
    "Ada": [80, 90, 70],
    "Ben": [60, 75, 65],
    "Chi": [90, 95, 85]
}
ave = 0
high_ave = 0
high_ave_name = ""
for i,j in students.items():
    total = 0
    for k in j:
        total += k
    ave = total/ len(j)
    print(f"Student: {i}\n Average: {ave:.2f}")
    if ave > high_ave:
        high_ave = ave
        high_ave_name = i
print(f"Highest average: {high_ave}\n Student Name: {high_ave_name}")
    