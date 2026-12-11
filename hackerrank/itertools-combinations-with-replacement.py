# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations_with_replacement

st , nb = input().split()

nb = int(nb)

st = list(x for x in st)
st.sort()

ls = list(combinations_with_replacement(st,nb))
ls.sort()
for i in ls:
    st = ''
    for i2 in i:
        st+=i2
    print(st)
