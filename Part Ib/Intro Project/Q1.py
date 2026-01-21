import numpy as np
import matplotlib.pyplot as plt
import matplotlib
##matplotlib.use("pgf")
##matplotlib.rcParams.update({
##    "pgf.texsystem": "pdflatex",
##    'font.family': 'serif',
##    'text.usetex': True,
##    'pgf.rcfonts': False,
##})

plt.rcParams['text.usetex'] = True

x = np.linspace(-5,0)
y = 2*x-3*np.sin(x)+5

plt.axhline(y = 0, color = "k", linestyle = "-", linewidth = 1)
plt.scatter([-2.883], [0], color="r", zorder = 10)
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.xlim(-5, 0)
plt.show()

##plt.savefig('fig.pgf')
