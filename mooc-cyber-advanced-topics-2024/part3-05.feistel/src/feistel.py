import sys
import random


class Hasher:
	def __init__(self, sbox):
		self.sbox = sbox

	def transform(self, key, data):
		# data is an array of size 4
		print("key", key)
		print("data", data)
		t = bytearray([key[i] ^ data[i] for i in range(4)])
		h = self.sbox[0][t[0]] + self.sbox[1][t[1]]
		h ^= self.sbox[2][t[2]]
		h += self.sbox[3][t[3]]
		h &= 0xFFFFFFFF # take care of overflow
		return h.to_bytes(4, 'little')


class Feistel:
	def __init__(self, keys, roundf):
		self.keys = keys
		self.roundf = roundf
	

	def bitwise_xor_bytes(self, a, b):
		result_int = int.from_bytes(a, byteorder="little") ^ int.from_bytes(b, byteorder="little")
		return result_int.to_bytes(max(len(a), len(b)), byteorder="little")

	def encode(self, plain):
		# plain is an array of length 8 it is a massage to encrypt
		cipher = bytearray(plain)
		print("cipher in the begining", cipher)
		# write code here

			

        #first 4 bytes of cipher  are L0 and other 4 are R0
		print("rounds", len(self.keys))
		Lim1 = bytes(cipher[:4])
		Rim1 = cipher[-4:]
		
		
		for i in range(len(self.keys)):
			Li = Rim1
			print("self keys", self.keys)
			temp =  self.roundf(self.keys[i], Rim1)
			print("Lim1",)
			print("temp", temp)

			#Ri = self.bitwise_xor_bytes(Lim1, temp)
			Ri = bytes([Lim1[i] ^ temp[i] for i in range(4)])
			Lim1 = Li
			Rim1 = Ri
			
		cipher = Li[:]
		cipher += Ri
		return cipher


	def decode(self, cipher):
		# cipher is a byte array of length 8
		plain = bytearray(cipher)

		# write code here

		Li = plain[:4]
		Ri = bytes(plain[-4:])
		
		
		for i in range(len(self.keys)-1, -1, -1):
			print("self keys", self.keys)
			print("iter", i)
			Rim1 = Li
			temp =  self.roundf(self.keys[i], Li)
			
			print("temp", temp)
			Lim1 = bytes([Ri[i] ^ temp[i] for i in range(4)])
			#Lim1 = self.bitwise_xor_bytes(Ri, temp)
			Li = Lim1
			Ri = Rim1
			
			

		print("Lim1", Lim1)
		print("Rim1", Rim1)		

		plain = Lim1[:]
		plain += Rim1
		

		return plain


def main(argv):
	sbox = [[random.getrandbits(32) for r in range(256)] for i in range(4)]
	hasher = Hasher(sbox) 

	keys = [random.getrandbits(32).to_bytes(4, 'little') for i in range(int(argv[2]))]
	f = Feistel(keys, hasher.transform)
	

	msg = argv[1]
	print('Message:', msg)

	cipher = f.encode(msg.encode())
	print('After encoding:', cipher)

	plain = f.decode(cipher)
	print('After decoding:', plain)


if __name__ == "__main__":
	if len(sys.argv) != 3 or len(sys.argv[1]) != 8:
		print('usage: python %s message rounds' % sys.argv[0])
		print('message should be 8 characters')
	else:
		main(sys.argv)
