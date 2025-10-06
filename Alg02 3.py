Y = [['y',[0,2,3],'u',0,-1,0],#[label,edges,visited,matching,predecessor,address]
     ['y',[0,4],'u',4,-1,1],
     ['y',[1,2,3,5],'u',1,-1,2],
     ['y',[4],'u',-1,-1,3],
     ['y',[2,3,5],'u',2,-1,4]]
X = [['x',[0,1],'u',0,-1,0],
     ['x',[2],'u',2,-1,1],
     ['x',[0,2,4],'u',4,-1,2],
     ['x',[0,2,4],'u',-1,-1,3],
     ['x',[1,3],'u',1,-1,4],
     ['x',[2,4],'u',-1,-1,5]]

Ux = []
L = []
for i in range(len(X)):
    if(X[i][3]<0):
        Ux.append(X[i]) #unmatched vertices in X
        L.append(X[i])  # copy to L
        X[i][2]='v' #mark vertices in X visited
while len(L)>0: #while L contains a vertex
    a = L.pop(0) #pop first item of L to a
    if(a[0]=='x'): #if a is in X
        for i in range(len(a[1])):# joined to a
            if(a[1][i]!=a[3] and Y[a[1][i]][2]=='u'): # unmatched neigbour and unvisited
                b = Y[a[1][i]] #b is unmatched unvisited neihbour of a
                b[2] = 'v' #mark b visited
                b[4] = a[5] #pred(b) <- a
                if b[3]<0: # b unmatched
                    P =[[b[0],b[5]+1]] # a list containing b
                    c = b
                    for j in range(len(Ux)):
                        while ((c[5]!=Ux[j][5] and c[0]=='x') or c[0]=='y') and c[4]>-1: #while c not in Ux
                            if(c[0]=='y'):
                                d = X[c[4]] # d = pred(c)
                            else:
                                d = Y[c[4]] # d = pred(c)
                            c = d
                            P.insert(0,[c[0],c[5]+1]) # add c to beginning of list
                    print(P)
                else:
                    if(b[3]> -1):
                        L.append(Y[b[5]]) # add b to the end of the list
    else:
        b = X[a[3]] #vertex in X joined to a by edge in M
        b[2] = 'v' # mark b visited
        b[4] = a[5] #pred(b) <- a
        L.append(b) # add b to the end of L


          

        
                







