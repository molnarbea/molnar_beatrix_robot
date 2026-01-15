def leiras():
    print("\nSokféle tevékenységet végeznek a környezetünkben az automaták, illetve a robotok. Egy egyszerű robot a végrehajtandó mozgását egy betűkből álló sorozattal, szóval kapja. Vízszintes síkban szabadon mozog, iránytűje segítségével pontosan be tudja tájolni magát. Az E, D, K vagy N betűk hatására egységnyit megy észak, dél, kelet vagy nyugat felé.\n")

def parancs_bekeres():
    parancs=input("Kérem A robot parancsait: ")
    return parancs

def parancs_felosztva(parancs, betu):
    szam=parancs.count(betu)
    return szam

def legrovidebb_ut(parancs):
    e=parancs_felosztva(parancs, "E")
    d=parancs_felosztva(parancs, "D")
    n=parancs_felosztva(parancs, "N")
    k=parancs_felosztva(parancs, "K")

    if e>d:
        e-=d
        d=0
    elif d>e:
        d-=e
        e=0
    else:
        e=0
        d=0
    
    if n>k:
        n-=k
        k=0
    elif k>n:
        k-=n
        n=0
    else:
        k=0
        n=0
    print(f"Egy legrövidebb út parancsszava: {"E"*e}{"D"*d}{"N"*n}{"K"*k}")


def robot():
    leiras()
    parancs=parancs_bekeres()
    e=parancs_felosztva(parancs, "E")
    d=parancs_felosztva(parancs, "D")
    n=parancs_felosztva(parancs, "N")
    k=parancs_felosztva(parancs, "K")
    print(f"E betűk száma: {e}")
    print(f"D betűk száma: {d}")
    print(f"N betűk száma: {n}")
    print(f"K betűk száma: {k}")
    legrovidebb_ut(parancs)