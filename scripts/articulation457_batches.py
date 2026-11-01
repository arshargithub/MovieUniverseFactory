"""Bounded native frame groups, including the repeated control frame."""
def batches():
    pending=[f for f in range(276,368) if f!=333]
    return [[333,*pending[i:i+15]] for i in range(0,len(pending),15)]
