def MC():
    a=Acteur('M',(0,0,0),0,2); m=Corps(a,'Male1_B24_WalkToCrouch',.6,7.6,10,(0,-.6)); a.rig.location=(0,0,0)
    mur=mat('mur9',(.34,.26,.19),.9); sol=mat('sol9',(.24,.14,.08),.5); box((0,5.2,1.5),(9,.1,3),mur); box((0,1,-.05),(9,10,.1),sol)
    light('AREA',(-2,-2.6,2.6),150,(1,.80,.58),1.3,target=(0,-.3,1.1)); light('AREA',(2.6,1.5,2.4),170,(.5,.65,1),1.2,target=(0,-.3,1.1)); light('AREA',(0,-4,1.5),18,(1,.9,.8),2,target=(0,0,1.2)); light('AREA',(1.5,3.5,2.6),90,(1,.7,.4),1,target=(0,4.5,1)); put=cam((0,-1,1),(0,1,1),45,2.8); h=lisse(m.hanche,14)
    def u(t):
        i=int(round(t*24)); m.bouger(i); C.view_layer.update(); k=smooth(4.5,6,t); e=a.eye(); a.fingers('L',18); a.fingers('R',18); g=a.rig.matrix_world@a.pb['head'].matrix; c=h[min(i,m.N-1)]
        a.face(t,{'triste':.6*(1-k)+.15,'tendre':.9*k},V((c[0]*.5+.1,-4,1.0)),tears=0); put((.3,-4.6,1.35-.25*k),(c[0]*.7,c[1]*.5,.98-.28*k),V((c[0],c[1]-.1,1.3)))
    return u
SC['MC']=MC
