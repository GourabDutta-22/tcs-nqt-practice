import json, random, math
from pathlib import Path
r=random.Random(42)
def arr(a): return str(len(a))+'\n'+' '.join(map(str,a))+'\n'
def nums(s): return list(map(int,s.split()))
def second(s):
 a=sorted(set(nums(s)[1:])); return a[-2] if len(a)>1 else -1
def pal(s):
 n=int(s); return str(n>=0 and str(n)==str(n)[::-1]).lower()
def primes(s):
 n=int(s); a=bytearray(b'\1')*n
 if n>0:a[0]=0
 if n>1:a[1]=0
 for p in range(2,math.isqrt(max(0,n-1))+1):
  if a[p]: a[p*p:n:p]=b'\0'*((n-1-p*p)//p+1)
 return sum(a)
def missing(s):
 n,*a=nums(s); return n*(n+1)//2-sum(a)
def longest(s):
 last={}; left=best=0
 for i,c in enumerate(s.rstrip('\n')):
  left=max(left,last.get(c,-1)+1);last[c]=i;best=max(best,i-left+1)
 return best
def maxsub(s):
 a=nums(s)[1:]; best=cur=a[0]
 for x in a[1:]:cur=max(x,cur+x);best=max(best,cur)
 return best
def valid(s):
 stack=[]; pairs={')':'(',']':'[','}':'{'}
 for c in s.strip():
  if c in '([{':stack.append(c)
  elif not stack or stack.pop()!=pairs[c]:return 'false'
 return str(not stack).lower()
def coins(s):
 n,amount,*a=nums(s);d=[0]+[amount+1]*amount
 for x in range(1,amount+1):
  d[x]=min([d[x-c]+1 for c in a if c<=x],default=amount+1)
 return d[-1] if d[-1]<=amount else -1
Q=[]
def add(id,tier,title,topic,diff,slug,num,desc,fmt,ref,inputs):
 Q.append(dict(id=id,tier=tier,title=title,topic=topic,diff=diff,lc='https://leetcode.com/problems/'+slug+'/',lcn=num,desc=desc,fmt=fmt,tests=[dict(i=s,o=str(ref(s))+'\n',h=k>=2) for k,s in enumerate(inputs)]))
add('second','ninja','Second Largest Element','Arrays','Easy','third-maximum-number',414,'Find the second distinct largest integer, or -1 if fewer than two distinct values exist. 1 ≤ n ≤ 100000; values are signed 32-bit integers. LeetCode 414 is a related variant.','Input: n, followed by n integers.\nOutput: second distinct largest integer or -1.',second,[arr([4,7,7,2]),arr([5,5]),arr([-5,-2,-9]),arr([1]),arr([2147483647,-2147483648]),arr(list(range(100000)))])
add('pal','ninja','Palindrome Number','Math','Easy','palindrome-number',9,'Determine whether a signed 32-bit integer reads identically forwards and backwards. Negative numbers are not palindromes.','Input: one integer.\nOutput: true or false (lowercase).',pal,['121\n','-121\n','0\n','10\n','123454321\n','2147483647\n'])
add('primes','ninja','Count Primes','Math / Sieve','Medium','count-primes',204,'Count prime integers strictly less than n. 0 ≤ n ≤ 5000000.','Input: n.\nOutput: count.',primes,['10\n','0\n','1\n','2\n','3\n','100000\n','4999999\n'])
a=list(range(100001));a.remove(54321);r.shuffle(a)
add('missing','ninja','Missing Number','Arrays / Math','Easy','missing-number',268,'An array contains n distinct integers from 0 through n. Find the one missing integer. 1 ≤ n ≤ 100000.','Input: n, then n integers.\nOutput: missing integer.',missing,[arr([3,0,1]),arr([0,1]),arr([1]),arr([0]),arr([2,3,1]),arr(a)])
add('longest','digital','Longest Substring Without Repeating Characters','Sliding Window','Medium','longest-substring-without-repeating-characters',3,'Find the length of the longest contiguous substring containing no repeated characters. The string contains printable ASCII characters and may be empty; length ≤ 100000.','Input: one line (spaces are significant).\nOutput: maximum length.',longest,['abcabcbb\n','bbbbb\n','\n',' \n','abba\n','pwwkew\n',''.join(r.choices('abcdefghijklmnopqrstuvwxyz0123456789',k=100000))+'\n'])
add('maxsub','digital','Maximum Subarray','Kadane / DP','Medium','maximum-subarray',53,'Find the largest sum of a nonempty contiguous subarray. 1 ≤ n ≤ 100000; values range from -100000 to 100000. Use 64-bit totals.','Input: n, then n integers.\nOutput: maximum sum.',maxsub,[arr([-2,1,-3,4,-1,2,1,-5,4]),arr([1]),arr([-8,-2,-5]),arr([0,0]),arr([100000]*100000),arr([r.randint(-1000,1000) for _ in range(100000)])])
add('valid','digital','Valid Parentheses','Stack','Easy','valid-parentheses',20,'Check whether all brackets are correctly matched and nested. Only ()[]{} are present; length ≤ 100000. Empty is valid.','Input: one line of brackets.\nOutput: true or false (lowercase).',valid,['()[]{}\n','([)]\n','\n',']\n','((\n','{[()]}\n','('*50000+')'*50000+'\n','('*50000+']'*50000+'\n'])
add('coins','digital','Minimum Coins','Dynamic Programming','Medium','coin-change',322,'Given positive coin denominations with unlimited supply, find the fewest coins totaling amount, or -1 if impossible. 1 ≤ n ≤ 12; 0 ≤ amount ≤ 10000; denominations ≤ 100000.','Input: n amount, then n denominations.\nOutput: minimum coin count or -1.',coins,['3 11\n1 2 5\n','1 3\n2\n','1 0\n7\n','3 6\n1 3 4\n','2 7\n4 6\n','12 10000\n1 7 11 23 49 103 127 251 503 1009 2003 4001\n'])
Path(__file__).with_name('questions.js').write_text('// Add a question by appending an object with the same fields; h:false marks a visible sample. Prefer adding it to generate_tests.py and regenerating this file. IDs must be unique.\nconst QUESTIONS = '+json.dumps(Q,ensure_ascii=False,separators=(',',':'))+';\n')
print(sum(len(q['tests']) for q in Q),'tests generated')
