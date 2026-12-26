# https://github.com/robe2222555/atcoder-lib/blob/main/1_データ構造/区間/BIT/Dynamic_2D_BIT.py

class DynamicBIT2D:
	"""
	動的 2 次元 BIT: 長方形領域sum, 1点加算
	先読みなしでオンライン実装
	内部は 1-indexed実装だけど，インターフェイスは 0-base
	codon でも可能
	"""
	def __init__(self, H,W):
		self.H = H
		self.W = W
		self.bit = dict()

	def sum(self, a,b,c,d):
		""" A[a,b)[c,d) の総和"""
		return self._sum(b,d) - self._sum(b,c) - self._sum(a,d) + self._sum(a,c)

	def _sum(self, r,c):
		""" A[0, r)[0, c) の総和	r,c は 0-base"""
		res = 0
		while r>0:
			nc = c
			while nc>0:
				res += self.bit.get(r*(self.W+1) + nc, 0)
				nc -= nc&-nc
			r -= r&-r
			continue
		return res
	
	def add(self, r,c, x):
		""" A[r][c] += x	r,c は 0-base"""
		r += 1
		c += 1
		while r<=self.H:
			nc = c
			while nc<=self.W:
				tmp = r*(self.W+1) + nc
				self.bit[tmp] = self.bit.get(tmp, 0) + x
				nc += nc&-nc
			r += r&-r
			continue
		return