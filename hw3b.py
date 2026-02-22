# ===============================
# HW3b - t Distribution
# ===============================

from math import sqrt,pi,exp

def simpson(fn,a,b,N=2000):

    if N%2==1:
        N+=1

    h=(b-a)/N
    s=fn(a)+fn(b)

    for i in range(1,N):
        x=a+i*h
        if i%2==0:
            s+=2*fn(x)
        else:
            s+=4*fn(x)

    return h*s/3

def gamma_func(alpha):

    def integrand(y):
        t=y/(1-y)
        return exp(-t)*(t**(alpha-1))/(1-y)**2

    return simpson(integrand,0,0.999999,4000)

def Km(m):
    return gamma_func((m+1)/2)/(sqrt(m*pi)*gamma_func(m/2))

def t_core(u,m):
    return (1+(u*u)/m)**(-(m+1)/2)

def t_cdf(z,m):

    if z==0:
        return 0.5

    sign=1 if z>0 else -1
    zz=abs(z)

    area=simpson(lambda u:t_core(u,m),0,zz,3000)

    return 0.5+sign*Km(m)*area

def main():

    print("\nHW3b - t Distribution\n")

    m=int(input("Enter degrees of freedom m: "))

    for i in range(3):
        z=float(input("Enter z value: "))
        print("F(z) =",t_cdf(z,m))

if __name__=="__main__":
    main()