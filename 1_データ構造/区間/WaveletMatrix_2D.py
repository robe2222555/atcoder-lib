# https://github.com/robe2222555/atcoder-lib/blob/main/1_データ構造/区間/WaveletMatrix_2D.py
# 参考: https://info.atcoder.jp/entry/algorithm_lectures/wavelet_matrix_basic

class BIT:
	def __init__(self, n):
		self.n = n              # 要素数
		self.bit = [0]*(n+1)    # 木の値
		self.data = [0]*(n+1)   # 要素の値　格納先は1-indexed

	def build(self, seq):
		for i in range(1, len(seq)+1):
			self.data[i] = seq[i-1]
			self.bit[i] = seq[i-1]
		for i in range(1, self.n+1):
			j = i + (i & -i)
			if j <= self.n:
				self.bit[j] += self.bit[i]

	
	def sum(self, l, r):
		# A[l, r) の総和
		return self._sum(r) - self._sum(l)

	def _sum(self, i):
		# A[0, i) の総和
		res = 0
		while i > 0:
			res += self.bit[i]
			rsb = i & -i
			i -= rsb
		return res
	
	
	def add(self, i, x, replace=False):
		# A[i]+=x  or  A[i] \gets x
		i += 1
		if replace:
			x -= self.data[i]
		self.data[i] += x
		while i <= self.n:
			self.bit[i] += x
			rsb = i & -i
			i += rsb

	def lower_bound(self, w):
		# sum(A[0, r)) < w を満たす最大の r
		if w<=0:
			return 0
		x=0
		r=1
		while r<=self.n:
			r=r<<1

		sz=r   # 配列の長さ
		while sz>0:
			if (x+sz <= self.n) and self.bit[x+sz]<w: # 採用
				w-=self.bit[x+sz]
				x+=sz
			sz=sz>>1

		return x

def popcnt32(x):
	x -= (x>>1) & 0x55555555
	x = (x & 0x33333333) + ((x>>2) & 0x33333333)
	x = (x + (x>>4)) & 0x0f0f0f0f
	return ((x*0x01010101)>>24) & 0xff

class BitVector:
	n: int
	dat: list[int]		# 0/1 列
	rank32: list[int]	# prefix sum
	def __init__(self, N):
		""" N: 配列長 """
		self.n = (N+31)//32
		self.dat = [0]*(self.n+1)
		self.rank32 = [0]*(self.n+1)

	def set(self, i):
		self.dat[i//32] |= 1<<(i&31)

	def build(self):
		for i in range(self.n):
			self.rank32[i+1] = self.rank32[i] + popcnt32(self.dat[i])

	def rank(self, i) -> int:
		return self.rank32[i//32] + popcnt32(self.dat[i//32] & (((1<<(i&31))-1)))


class Wavelet_Matrix:
	H: int
	N: int
	dat: list[BitVector]	# dat[h] := prefix_sum of dir

	def __init__(self, H, seq):
		"""
		H: bitの桁数
		seq: 数列
		"""
		self.H = H
		self.N = len(seq)
		self.dat = [BitVector(self.N+1) for _ in range(H)]
		seq = seq[:]

		left = []
		right = []
		for h in range(H)[::-1]:
			# h+1 -> h
			left.clear()
			right.clear()
			for i in range(self.N):
				dir = seq[i]>>h&1
				if dir: right.append(seq[i]); self.dat[h].set(i)
				else: left.append(seq[i])

			a,b = len(left), len(right)
			for i in range(a): seq[i] = left[i]
			for i in range(b): seq[a+i] = right[i]
			self.dat[h].build()

	def get_subtree_range(self, h:int, l:int, r:int):
		cnt1_l = self.dat[h].rank(l)
		cnt1_r = self.dat[h].rank(r)
		cnt0_all = self.N-self.dat[h].rank(self.N)
		return (l-cnt1_l, r-cnt1_r, cnt1_l+cnt0_all, cnt1_r+cnt0_all)


	def kth_smallest(self, l, r, k, h=None):
		if h is None: h=self.H
		#assert 0 <= k < r-l
		if h==0: return 0
		l0,r0, l1,r1 = self.get_subtree_range(h-1, l, r)
		left_size = r0-l0
		if k<left_size:	# 左部分木にある
			return self.kth_smallest(l0, r0, k, h-1)
		else:	# 右部分木にある
			return (1<<(h-1)) + self.kth_smallest(l1, r1, k-left_size, h-1)

