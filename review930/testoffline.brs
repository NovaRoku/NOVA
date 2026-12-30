sub Main()
    p=ncStart()
    if ncMoves(p).count()<>20 then return
    total=0
    for each mv in ncMoves(p)
        q=ncApply(p,mv.a,mv.t)
        total=total+ncMoves(q).count()
    end for
    if total<>400 then return
    print "opening passed"
    for level=1 to 3
        d=ncPlay(ncStart(),52,level)
        if d.marks.count()<>2 then return
        d=ncPlay(d.position,36,level)
        if d.position.w<>1 or d.cells[36]<>"P" or d.cells[52]<>" " then return
        print "bot";level
    end for
    p=ncStart()
    for each k in [53,45,12,28,54,38,3,39]
        d=ncPlay(p,k,0)
        p=d.position
    end for
    if d.status<>"Black wins by mate" then return
    p=ncStart()
    for each k in [52,36,8,16,36,28,11,27,28,19]
        d=ncPlay(p,k,0)
        p=d.position
    end for
    if d.cells[27]<>" " or d.cells[19]<>"P" then return
    p=ncStart()
    p.b[96]=0
    p.b[97]=0
    d=ncPlay(p,60,0)
    d=ncPlay(d.position,62,0)
    if d.cells[62]<>"K" or d.cells[61]<>"R" then return
    p=ncStart()
    p.b[31]=1
    p.b[21]=0
    d=ncPlay(p,8,0)
    d=ncPlay(d.position,0,0)
    if d.cols<>4 then return
    d=ncPlay(d.position,3,0)
    if d.cells[0]<>"N" then return
    print "OFFLINE PASS"
end sub
