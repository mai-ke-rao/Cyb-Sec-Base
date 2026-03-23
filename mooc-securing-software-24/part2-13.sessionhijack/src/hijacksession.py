import sys
import requests
import json


def test_session(address):
	# write your code here
	path = address + "/balance"
	N = 1
	while N<12:
		
		x = requests.get(path, cookies = {'sessionid' : 'session-'+str(N)})
		for y in x:
			strng = y.decode('utf-8')
			final = json.loads(strng)
			
		
		N = N+1
		if final["username"] == 'alice':
			return final["balance"]
	
	return "Posaftas mi kurac"
	
		
	



def main(argv):
	address = sys.argv[1]
	print(test_session(address))


# This makes sure the main function is not called immediatedly
# when TMC imports this module
if __name__ == "__main__": 
	if len(sys.argv) != 2:
		print('usage: python %s address' % sys.argv[0])
	else:
		main(sys.argv)
