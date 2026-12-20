# https://github.com/robe2222555/atcoder-lib/blob/main/2_アルゴリズム/ConvexHullTrick/CHTdeque.py
# verified by https://yukicoder.me/problems/no/3896

class CHTdeque:
	def __init__(self, N, is_max=0):
		"""
		N: 追加される直線の個数
		is_max: 最大値クエリならば x 軸で線対称をとってから最小値クエリで解く

		- L[lft, rgt) に直線を傾き降順に並べる
		- La に傾き，Lb に切片を格納
		- assert 追加される直線の傾きが単調である
		"""
		self.sgn = -1 if is_max else 1
		self.La = [0]*(2*N)
		self.Lb = [0]*(2*N)
		self.N = N
		self.lft = N
		self.rgt = N

	def reset(self):
		self.lft = self.N
		self.rgt = self.N

	def isneed(self, a1,b1, a2,b2, a3,b3):
		"""
		直線 a2x+b2 が最小値をとる x が存在するならば 1 else 0
		"""
		assert a1>=a2>=a3
		return (a2-a3)*(b2-b1) < (a1-a2)*(b3-b2)

	def add_line(self, a,b):
		"""
		直線 ax+b を追加
		assert 追加される直線の傾きが単調である
		"""
		a *= self.sgn
		b *= self.sgn
		if self.lft==self.rgt:
			self.La[self.lft] = a
			self.Lb[self.rgt] = b
			self.rgt += 1
			return
		
		if self.La[self.rgt-1] == a:
			# 傾きが同じ場合
			if self.Lb[self.rgt-1] <= b:
				return
			else:
				self.rgt -= 1
				self.add_line(a*self.sgn, b*self.sgn)
				return
		elif self.La[self.lft] == a:
			# 傾きが同じ場合
			if self.Lb[self.lft] <= b:
				return
			else:
				self.lft += 1
				self.add_line(a*self.sgn, b*self.sgn)
				return

		elif self.La[self.rgt-1] > a:
			# 単調減少ならば末尾に追加
			if self.rgt-self.lft==1:	# 1個ならば追加だけ
				self.La[self.rgt] = a
				self.Lb[self.rgt] = b
				self.rgt += 1
				return
			
			while not self.isneed(
				self.La[self.rgt-2], self.Lb[self.rgt-2],
				self.La[self.rgt-1], self.Lb[self.rgt-1],
				a,b
			):	# 最小値をとらないものは削除
				self.rgt -= 1
				if self.rgt-self.lft==1:
					break

			self.La[self.rgt] = a
			self.Lb[self.rgt] = b
			self.rgt += 1
			return
		else:	# assert self.La[self.lft] < a
			# 単調増加ならば先頭に追加
			if self.rgt-self.lft==1:	# 1個ならば追加だけ
				self.lft -= 1
				self.La[self.lft] = a
				self.Lb[self.lft] = b
				return
			
			while not self.isneed(
				a,b,
				self.La[self.lft], self.Lb[self.lft],
				self.La[self.lft+1], self.Lb[self.lft+1]
			):	# 最小値をとらないものは削除
				self.lft += 1
				if self.rgt-self.lft==1:
					break

			self.lft -= 1
			self.La[self.lft] = a
			self.Lb[self.lft] = b
			return

	def query_inc(self, x):
		"""
		x が単調増加ならば先頭からみる
		"""
		assert self.rgt-self.lft>0
		res = self.La[self.lft]*x + self.Lb[self.lft]

		while self.rgt-self.lft>=2:
			nx = self.La[self.lft+1]*x + self.Lb[self.lft+1]
			if res >= nx:	# 先頭を削除
				res = nx
				self.lft += 1
			else:
				break
		return res*self.sgn

	def query_dec(self, x):
		"""
		x が単調減少ならば末尾からみる
		"""
		assert self.rgt-self.lft>0
		res = self.La[self.rgt-1]*x + self.Lb[self.rgt-1]

		while self.rgt-self.lft>=2:
			nx = self.La[self.rgt-2]*x + self.Lb[self.rgt-2]
			if res >= nx:	# 末尾を削除
				res = nx
				self.rgt -= 1
			else:
				break
		return res*self.sgn

	def query(self, x):
		"""
		x が単調でない場合，極値を二分探索で求める
		"""
		assert self.rgt-self.lft>0
		l,r = self.lft, self.rgt-1
		while l<r:
			mid = (l+r)//2
			if self.La[mid]*x+self.Lb[mid] >= self.La[mid+1]*x+self.Lb[mid+1]:
				l = mid+1
			else:
				r = mid
		return self.sgn*(self.La[l]*x+self.Lb[l])