def bubble_sort(datos):
    a=list(datos)
    for fin in range(len(a)-1,0,-1):
        cambio=False
        for j in range(fin):
            if a[j]>a[j+1]: a[j],a[j+1]=a[j+1],a[j]; cambio=True
        if not cambio: break
    return a

def insertion_sort(datos,key=lambda x:x):
    a=list(datos)
    for i in range(1,len(a)):
        actual=a[i]; j=i-1
        while j>=0 and key(a[j])>key(actual):
            a[j+1]=a[j]; j-=1
        a[j+1]=actual
    return a

def selection_sort(datos):
    a=list(datos)
    for i in range(len(a)-1):
        m=i
        for j in range(i+1,len(a)):
            if a[j]<a[m]: m=j
        a[i],a[m]=a[m],a[i]
    return a

def merge_sort(datos,key=lambda x:x):
    a=list(datos)
    if len(a)<=1: return a
    m=len(a)//2; iz=merge_sort(a[:m],key); de=merge_sort(a[m:],key)
    out=[]; i=j=0
    while i<len(iz) and j<len(de):
        if key(iz[i])<=key(de[j]): out.append(iz[i]); i+=1
        else: out.append(de[j]); j+=1
    return out+iz[i:]+de[j:]

def quick_sort(datos,key=lambda x:x):
    a=list(datos)
    if len(a)<=1: return a
    piv=key(a[-1])
    menores=[x for x in a[:-1] if key(x)<=piv]
    mayores=[x for x in a[:-1] if key(x)>piv]
    return quick_sort(menores,key)+[a[-1]]+quick_sort(mayores,key)

def heap_sort(datos,key=lambda x:x):
    a=list(datos); n=len(a)
    def heapify(tam,r):
        mayor=r; iz=2*r+1; de=2*r+2
        if iz<tam and key(a[iz])>key(a[mayor]): mayor=iz
        if de<tam and key(a[de])>key(a[mayor]): mayor=de
        if mayor!=r: a[r],a[mayor]=a[mayor],a[r]; heapify(tam,mayor)
    for i in range(n//2-1,-1,-1): heapify(n,i)
    for fin in range(n-1,0,-1): a[0],a[fin]=a[fin],a[0]; heapify(fin,0)
    return a

def counting_sort(datos):
    a=list(datos)
    if not a: return []
    if any(not isinstance(x,int) for x in a): raise TypeError("solo enteros")
    mn,mx=min(a),max(a); c=[0]*(mx-mn+1)
    for x in a: c[x-mn]+=1
    return [i+mn for i,k in enumerate(c) for _ in range(k)]

def radix_sort(datos):
    a=list(datos)
    if any(not isinstance(x,int) or x<0 for x in a): raise ValueError("enteros no negativos")
    if not a: return []
    exp=1; mx=max(a)
    while mx//exp:
        c=[0]*10
        for x in a: c[(x//exp)%10]+=1
        for i in range(1,10): c[i]+=c[i-1]
        out=[0]*len(a)
        for x in reversed(a):
            d=(x//exp)%10; c[d]-=1; out[c[d]]=x
        a=out; exp*=10
    return a

def radix_sort_cadenas(codigos):
    a=list(codigos)
    if not a: return []
    n=len(a[0])
    if any(not isinstance(x,str) or len(x)!=n or not x.isdigit() for x in a):
        raise ValueError("cadenas numéricas de igual longitud")
    for pos in range(n-1,-1,-1):
        cubetas=[[] for _ in range(10)]
        for x in a: cubetas[int(x[pos])].append(x)
        a=[x for cubeta in cubetas for x in cubeta]
    return a

def bucket_sort(datos,key=lambda x:x,cantidad=None):
    a=list(datos)
    if not a: return []
    if any(not isinstance(key(x),(int,float)) or not 0<=key(x)<=1 for x in a):
        raise ValueError("claves en [0,1]")
    k=cantidad or len(a); cubetas=[[] for _ in range(k)]
    for x in a: cubetas[min(int(key(x)*k),k-1)].append(x)
    return [y for cubeta in cubetas for y in insertion_sort(cubeta,key)]
