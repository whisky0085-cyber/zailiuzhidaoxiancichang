import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
import os
ax = plt.figure().add_subplot()
x = np.arange(-3,3.1,0.3)
y = np.arange(-3,3.1,0.3)


X,Y = np.meshgrid(x,y)

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

def dB(x0 = 0,y0 = 0):
    x,y = sp.symbols("x y")
    I = sp.Matrix([0,0,1])
    # 直导线的位置坐标x0,y0
    
    r = sp.Matrix([x-x0,y-y0,0])
    B = I.cross(r)
    u = sp.lambdify((x,y),B[0])
    v = sp.lambdify((x,y),B[1])
    
    resultu = u(X,Y)
    resultv = v(X,Y)
    norm = np.sqrt(resultu**2 + resultv**2)
    return resultu,resultv,norm
    pass

resultu1,resultv1,norm1 = dB(-2,0)
resultu2,resultv2,norm2 = dB(2,0)
resultu3,resultv3,norm3 = dB(0,2)
resultu4,resultv4,norm4 = dB(0,-2)

ax.quiver(X,Y,resultu1/norm1 - resultu2/norm2 - resultu3/norm3 + resultu4/norm4,resultv1/norm1 - resultv2/norm2 - resultv3/norm3 + resultv4/norm4)


ax.set_aspect('equal')
# ax.axhline(0 , color= 'red' , linewidth=0.5)
# ax.axvline(0 , color='green' , linewidth=0.5)
ax.grid(color='gray' , linestyle='--' , linewidth=0.5)
ax.plot(-2 ,0 , 'ro' ,linewidth = 10,markersize=5)
ax.plot(2 ,0 , 'rx' ,linewidth = 10,markersize=5)
ax.plot(0 ,2 , 'rx' ,linewidth = 10,markersize=5)
ax.plot(0 ,-2 , 'ro' ,linewidth = 10,markersize=5)

circle1 = Circle((-2 ,0) ,0.3 , fill=False , color = 'r' )
circle2 = Circle((2 ,0) ,0.3 , fill=False , color = 'r' )
circle3 = Circle((0 ,2) ,0.3 , fill=False , color = 'r' )
circle4 = Circle((0 ,-2) ,0.3 , fill=False , color = 'r' )
ax.add_patch( circle1 )
ax.add_patch( circle2 )
ax.add_patch( circle3 )
ax.add_patch( circle4 )
ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_title('四根载流直导线')
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name + '.pdf',format = 'pdf',dpi = 300)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
