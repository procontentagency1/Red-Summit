# builds web/_prof_X.html from any copy of the page
import sys,re
src=open('test/prof_tail.js').read()
s=open(sys.argv[1]).read()
tail="msg.textContent='Geser bulatan kiri buat nyetir."
s=s.replace(tail,src+tail,1).replace("R.setAnimationLoop(frame);","frame(performance.now()+16); frame(performance.now()+32);")
open(sys.argv[2],'w').write(s)
