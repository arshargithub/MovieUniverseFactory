"""Reconcile the current held trial, then dispatch its admitted native successor."""
import subprocess,sys
py=sys.executable
old,cycle,new,phase,why=sys.argv[1:]
for cmd in [
 ['results/sikh556-beard/comparison.py',old,cycle],
 ['results/sikh555-rider/reject.py',old,cycle,why],
 ['results/sikh556-beard/evaluate_current.py',old,cycle,'FAIL',why],
 ['results/sikh563-groom/run.py',phase,new,old+':'+cycle,'--essential-views','--extra','323,353,354,356']]:
    subprocess.run([py,*cmd],check=True)
