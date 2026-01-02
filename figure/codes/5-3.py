import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
import os
ax = plt.figure().add_subplot(projection='3d')
x = np.arange(-3,3,0.15)
y = np.arange(-3,3,0.15)
z = [0]

X,Y,Z = np.meshgrid(x,y,z)

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题



# ax.plot([-1,-1],[-1,-1],[-1,1],linewidth = 5,c = 'r',linestyle='-')
# ax.plot(np.array([-1,-1]),np.array([1,1]),np.array([-1,1]),linewidth = 5,c = 'r')
# ax.quiver(-1,-1,1,0,0,1,color = 'y',length = 0.5)
# ax.quiver(-1,1,-1,0,0,-1,color = 'y',length = 0.5)
theta = np.arange(0,2*np.pi,0.01)
y = 1*np.cos(theta)
z = 1*np.sin(theta)
x1 = np.zeros(y.shape)-1
x2 = np.zeros(y.shape)+1
x3 = np.zeros(y.shape)-2
x4 = np.zeros(y.shape)+2
ax.plot(x1,y,z,linewidth = 5,c = 'r',linestyle='-')
ax.plot(x2,y,z,linewidth = 5,c = 'r',linestyle='-')
ax.plot(x3,y,z,linewidth = 5,c = 'r',linestyle='-')
ax.plot(x4,y,z,linewidth = 5,c = 'r',linestyle='-')

ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_zlabel('z轴')
ax.set_title('两根载流直导线周围磁场')


def dB(x0 = 0,y0 = 0):
    x,y = sp.symbols("x y")
    I = sp.Matrix([0,0,1])
    # 直导线的位置坐标x0,y0
    
    r = sp.Matrix([x-x0,y-y0,0])
    B = I.cross(r)
    u = sp.lambdify((x,y),B[0])
    v = sp.lambdify((x,y),B[1])
    w = Z * 0
    resultu = u(X,Y)
    resultv = v(X,Y)
    norm = np.sqrt(resultu**2 + resultv**2)
    return resultu,resultv,w,norm
    pass

resultu1,resultv1,w1,norm1 = dB(-2,-1)
resultu2,resultv2,w2,norm2 = dB(-2,1)
resultu3,resultv3,w3,norm3 = dB(-1,1)
resultu4,resultv4,w4,norm4 = dB(-1,-1)
resultu = (resultu1/norm1 - resultu2/norm2 - (resultu3/norm3 - resultu4/norm4))
resultv = (resultv1/norm1 - resultv2/norm2 - (resultv3/norm3 - resultv4/norm4))


resultu5,resultv5,w1,norm5 = dB(1,-1)
resultu6,resultv6,w2,norm6 = dB(1,1)
resultu7,resultv7,w3,norm7 = dB(2,1)
resultu8,resultv8,w4,norm8 = dB(2,-1)
resultu2 = (resultu5/norm5 - resultu6/norm6 - (resultu7/norm7 - resultu8/norm8))
resultv2 = (resultv5/norm5 - resultv6/norm6 - (resultv7/norm7 - resultv8/norm8))


ax.quiver(X,Y,Z,resultu - resultu2,resultv - resultv2,(w1) * 0,length = 0.1)


ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_zlabel('z轴')
ax.set_title('通电螺线管同名相斥')
ax.set_aspect('equal')
ax.view_init(elev=70, azim=45)  # 调整仰角和方位角
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name + '.pdf',format = 'pdf',dpi = 900)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()