#!/usr/bin/env python3
import sys
import socket

import random
import string
from string import ascii_lowercase # string containing all lower-case alphabets letters



def decode(ciphertext, frequencies):
	# ciphertext is a string, frequencies is a dictionary with entries {letter:  float}
	cLetterCount = {letter: 0 for letter in string.ascii_lowercase}
	cLetterSorted = list(string.ascii_lowercase)
	freqSorted = list(string.ascii_lowercase)
	
	totalLetterCount = 0
	charArrayCText = [char for char in ciphertext if char not in (' ', '\n')]
	print("\nchar array\n", charArrayCText)
	for cl in list(ciphertext):
		for lc in cLetterCount:
			if lc == cl:
				cLetterCount[lc] = cLetterCount[lc] + 1
				totalLetterCount = totalLetterCount + 1
	print("cLetterCount", cLetterCount)
	print("totalLetterCount",totalLetterCount)


	# Bubble sorting ciphertext letter count dictionary into tuple array and values of frequencies into regular array 
	cLC_Array = list(cLetterCount.items())
	freqValArray = list(frequencies.items())
	
	for mx in range(len(cLC_Array)-1, -1, -1):
		swapped = False
		for i in range(mx):
			if cLC_Array[i][1] < cLC_Array[i+1][1]:
				cLC_Array[i], cLC_Array[i+1] = cLC_Array[i+1], cLC_Array[i]
				swapped = True
		if not swapped:
			break

	for mx in range(len(freqValArray)-1, -1, -1):
		swapped = False
		for i in range(mx):
			if freqValArray[i][1] < freqValArray[i+1][1] :
				freqValArray[i], freqValArray[i+1] = freqValArray[i+1], freqValArray[i]
				swapped = True
		if not swapped:
			break
	print("cLc_Array", cLC_Array)
	

	clear = ''
	

	print("clear", clear)

	# Find and match freqValArray values corresponding with ciphertext values.
	# Create bubble sorted list of tuples corresponding to cLetterCount. 
	# Use indexies you aquired in step 1
	# And than match it.
	
	fIndexies = list()

	for letter in ciphertext:
		if letter.islower():
			# Find the index based on the first element of the cLC_Array array of tuples 
			index = next((i for i, tup in enumerate(cLC_Array) if tup[0] == letter), -1)
			
			clear += freqValArray[index][0]
							


			
		else:
			clear += letter

	return clear


def main(argv):
	text = argv[1]
	frequencies = {'a': 0.09097387173396673, 'b': 0.014014251781472685, 'c': 0.010807600950118764, 'd': 0.047149643705463186, 'e': 0.10380047505938242, 'f': 0.008669833729216151, 'g': 0.0172209026128266, 'h': 0.08776722090261281, 'i': 0.04928741092636579, 'j': 0.00011876484560570071, 'k': 0.009738717339667458, 'l': 0.056769596199524944, 'm': 0.019358669833729216, 'n': 0.08135391923990498, 'o': 0.06638954869358671, 'p': 0.006532066508313539, 'q': 0.00011876484560570071, 'r': 0.035391923990498814, 's': 0.05890736342042756, 't': 0.06959619952494062, 'u': 0.016152019002375298, 'v': 0.012945368171021378, 'w': 0.02149643705463183, 'x': 0.00011876484560570071, 'y': 0.01828978622327791, 'z': 0.00011876484560570071}
	print(decode(text, frequencies))



if __name__ == "__main__":
	 main(sys.argv)