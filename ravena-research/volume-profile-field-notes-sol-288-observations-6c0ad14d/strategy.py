indicator("Profile field notes", overlay=True)
levels = df.close * float('nan')
stats = {}
def add(label, hit):
    a = stats.setdefault(label, [0,0])
    a[0] += int(hit)
    a[1] += 1
for i in range(30,len(df)-6,6):
    w = df.iloc[i-30:i]
    x = df.iloc[i]
    future = df.iloc[i+1:i+7]
    lo = min(w.low)
    hi = max(w.high)
    step = (hi-lo)/12
    if step <= 0: continue
    bins = [0.0]*12
    for p,v in zip(w.close,w.volume):
        bins[min(11,int((p-lo)/step))] += v
    k = bins.index(max(bins))
    poc = lo+(k+0.5)*step
    levels.iloc[i] = poc
    vw = sum(w.close*w.volume)/sum(w.volume)
    hit = any(l<=poc<=h for l,h in zip(future.low,future.high))
    add('nearVW' if abs(vw-poc)<=step else 'farVW',hit)
    if not x.low<=poc<=x.high: add('untouched',hit)
    if lo<=x.close<hi:
        j = min(11,int((x.close-lo)/step))
        add('dense' if bins[j]>=sum(bins)/12 else 'thin',abs(future.close.iloc[-1]-x.close)>=step)
    if x.high>hi:
        add('reject' if x.close<hi else 'hold',hit)
        if x.close<hi: add('red' if x.close<x.open else 'green',hit)
    if w.close.iloc[0]<w.close.iloc[10]>w.close.iloc[20]<w.close.iloc[-1] and w.close.iloc[-1]>w.close.iloc[10] and w.close.iloc[20]>w.close.iloc[0]:
        add('legs',hit)
    else: add('other',hit)
print(stats)
plot(levels, "Sampled POC", color="#E6B479", style="circles")
