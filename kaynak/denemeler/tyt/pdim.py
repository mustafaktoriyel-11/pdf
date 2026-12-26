def dim(x1,y1,x2,y2,s,dx=0,dy=0,c=G):
    v=x1==x2; e=5
    return ln(x1,y1,x2,y2,c,1.5)+(ln(x1-e,y1,x1+e,y1,c,1.5)+ln(x1-e,y2,x1+e,y2,c,1.5) if v else ln(x1,y1-e,x1,y1+e,c,1.5)+ln(x2,y1-e,x2,y1+e,c,1.5))+tx((x1+x2)/2+dx,(y1+y2)/2+dy,s,14,c)
