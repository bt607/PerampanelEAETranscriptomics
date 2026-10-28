#SlideShow Eighteen

#Test pylab installation---------------
from pylab import *
x = randn(10000)
hist(x, 100)
show()

#Download some data----------------------
from data import *
print(genes)
print(data['AA055368'])
print(t1data['AA055368'])

#Scatter plot---------------------------
from pylab import *
from data import *
plot(data['AA055368'])
show()

from pylab import *
from data import *
plot(data['AA055368'],
     data['R31679'],'.')
show()

#Histogram & Boxplot---------------------
from pylab import *
from data import *
hist(data['AA055368'])
show()

from pylab import *
from data import *
hist([t1data['AA055368'],
      t2data['AA055368']])
show()

from pylab import *
from data import *
boxplot([t1data['AA055368'],
         t2data['AA055368']])
show()

#Heatmap-------------------------------
from pylab import *
from data import *
pcolor(tmdata)
show()

from pylab import *
from data import *
pcolor(tmdata)
clim((-6,6))
gci().set_cmap(cm.RdYlGn)
colorbar()
ylim([nsmpl,0])
axis('tight')
xlabel('Gene')
ylabel('Sample')
show()
# savefig('colormap.png',dpi=150)

#Seaborn Example--------------------------
import seaborn as sns
import matplotlib.pyplot as plt
from data import df
sns.histplot(df, x='AA055368')
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt
from data import df
sns.histplot(df, x='AA055368',
                 hue='TUMOUR')
plt.show()

#Plotly---------------------------------
import plotly.express as px
from data import df
fig = px.histogram(df, x='AA055368')
fig.show()

import plotly.express as px
from data import df
fig = px.histogram(df, x='AA055368',
                   color='TUMOUR')
fig.show()

#Differential Dataset Analysis----------
from pylab import *
from data import *

g2t = {}
for g in genes:
    g2t[g] = tstatistic(t1data[g],t2data[g])
x = g2t.values()
hist(x)
show()

bytstat = sorted(genes,key=g2t.get)
print("Min:", bytstat[0], min(x))
print("Max:", bytstat[-1], max(x))

from pylab import *#-------------------
from data import *

g2t = {}
for g in genes:
    g2t[g] = tstatistic(t1data[g], t2data[g])

bytstat = sorted(genes, key=g2t.get)
gene = bytstat[0]

boxplot([t1data[gene], t2data[gene]])
title(gene)
show()

#Correlated Genes-----------------------
from pylab import *
from data import *

gp2rho = {}
for i in range(ngene):
    for j in range(i+1,ngene):
        gi = genes[i]
        gj = genes[j]
        gp2rho[(gi,gj)] = corrcoef(data[gi],data[gj])[0,1]
hist(gp2rho.values())
show()
sx = sorted(gp2rho.keys(),key=gp2rho.get)
print(sx[0],sx[-1])

from pylab import *#------------------
from data import *

gp2rho = {}
for i in range(ngene):
    for j in range(i+1,ngene):
        gi = genes[i]
        gj = genes[j]
        gp2rho[(gi,gj)] = corrcoef(data[gi],data[gj])[0,1]

sx = sorted(gp2rho.keys(),key=gp2rho.get)
bestpair = sx[-1]
gi = bestpair[0]
gj = bestpair[1]

plot(data[gi],data[gj],'.')
show()