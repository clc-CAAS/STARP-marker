import numpy as np
import matplotlib.pyplot as plt

n_list = []
infile3 = open('all_heterozygote.txt', 'r')
for line in infile3:
    list1 = line.strip().split()
    n_list.append(list1[0])
infile3.close()

outfile = open('pearson_corrcoef.csv', 'w')

for fn in n_list:
    n1 = fn      #需要更改的文件
    n2 = '179_samples_400wSNP_heterozygote.csv'                         #标准对照文件
    infile1 = open(n1, 'r') 
    infile2 = open(n2,'r') 

    list_x = []
    for line in infile1:
        list1 = line.strip().split(',')
        if list1[0] == 'sample':
            continue
        else:
            list_x.append(int(list1[1]))
    list_y = []
    for line in infile2:
        list1 = line.strip().split(',')
        if list1[0] == 'sample':
            continue
        else:
            list_y.append(int(list1[1]))
        
    infile1.close()
    infile2.close()

    x_simple = np.array(list_x)
    y_simple = np.array(list_y)

    my_rho = np.corrcoef(x_simple, y_simple)

    outfile.write(fn + ',' + n2 + ',' + str("{:.3f}".format(my_rho[0,1])) + '\n')
outfile.close()

