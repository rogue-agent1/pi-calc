#!/usr/bin/env python3
"""pi_calc - Pi digit calculator."""
import sys,argparse,json,decimal
def chudnovsky(digits):
    decimal.getcontext().prec=digits+10
    C=decimal.Decimal(426880)*decimal.Decimal(10005).sqrt()
    K,M,X,L,S=decimal.Decimal(6),decimal.Decimal(1),decimal.Decimal(1),decimal.Decimal(13591409),decimal.Decimal(13591409)
    for i in range(1,digits):
        M=M*(K**3-16*K)/((i)**3)
        K+=12;X*=-262537412640768000;L+=545140134
        S+=decimal.Decimal(M*L)/X
    return C/S
def leibniz(terms):
    s=0
    for i in range(terms):s+=(-1)**i/(2*i+1)
    return s*4
def main():
    p=argparse.ArgumentParser(description="Pi calculator")
    p.add_argument("--digits",type=int,default=50)
    p.add_argument("--method",choices=["chudnovsky","leibniz"],default="chudnovsky")
    args=p.parse_args()
    if args.method=="chudnovsky":
        pi=str(chudnovsky(args.digits))[:args.digits+1]
        print(json.dumps({"method":"chudnovsky","digits":args.digits,"pi":pi}))
    else:
        terms=args.digits*1000
        pi=leibniz(terms)
        print(json.dumps({"method":"leibniz","terms":terms,"pi":str(pi)[:args.digits+1]}))
if __name__=="__main__":main()
