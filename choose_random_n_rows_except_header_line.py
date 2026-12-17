#!/usr/bin/python
import os
import argparse
import re
import random

parser=argparse.ArgumentParser(description='')
parser.add_argument('-i3', type = str, help='')
parser.add_argument('-o', type = str, help='')
parser.add_argument('-n', type = int ,help=' the number of random rows ')

args=parser.parse_args()
debug=True

#eg:python3 choose_random_n_rows_except_header_line.py -i3 result_7_306_designed_starp_successful.txt -o result_7_306_designed_starp_successful_random_5.txt -n 5

infile = open(args.i3, 'r')
outfile = open(args.o, 'w')
name_list = []
for line in infile:
	list1 = line.strip().split('\t')
	if list1[0] == '#CHROM':
		outfile.write(line)
	else:
		name = list1[0]+list1[1]
		name_list.append(name)

newlist = random.sample(name_list, args.n)
#print(newlist)
infile.seek(0, 0)
for line in infile:
	list1 = line.strip().split('\t')
	if list1[0] == '#CHROM':
		continue
	else:
		name = list1[0] + list1[1]
		if name in newlist:
			outfile.write(line)


infile.close()
outfile.close()
