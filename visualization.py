import csv
import numpy as np
import matplotlib.pyplot as plt

def readerfile(file):
    output=[]
    with open (file,'r',newline="") as csvfile:
        csvreader =csv.reader(csvfile)
        header=next(csvreader)
        
        for row in csvreader:
            output.append([row[0],
                          row[1],
                          int(row[2]),
                          row[3],
                          row[4],
                          int(row[5]),
                          int(row[6]),
                          int(row[7])
                          ])
    return np.array(output, dtype=object), np.array(header)
output,header =readerfile("student_records.csv")
print(output)
print(header)
def plot(output):
    plt.plot(output[:,3],color="b")
    plt.title("SEX AND AGE DISTRIBUTION")
    plt.xlabel("gender")
    plt.ylabel("age")
    plt.show()
plot(output)