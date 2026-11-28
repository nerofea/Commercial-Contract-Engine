def allocate(d):
    total=d["total"]; shares=d["shares"]
    if type(total) is not int or not 0<=total<=10**15 or not isinstance(shares,dict) or not 1<=len(shares)<=100: raise ValueError("invalid total or shares")
    if any(not k or type(v) is not int or v<0 for k,v in shares.items()) or sum(shares.values())!=10000: raise ValueError("shares must sum to 10000 basis points")
    out={k:total*v//10000 for k,v in shares.items()}
    remainder=total-sum(out.values())
    order=sorted(shares,key=lambda k:(-(total*shares[k]%10000),k))
    for k in order[:remainder]: out[k]+=1
    return {"allocations":out,"total":total,"mode":"simulation"}
