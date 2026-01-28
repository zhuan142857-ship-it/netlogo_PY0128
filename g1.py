import matplotlib.pyplot as plt
import numpy as np

# 初始化：10个点的 x, y 坐标
pos = np.random.rand(10, 2)

plt.ion() # 开启交互模式
fig, ax = plt.subplots()
scat = ax.scatter(pos[:,0], pos[:,1])
ax.set_xlim(0, 1), ax.set_ylim(0, 1)

while True:
    # 移动：给坐标增加一个小的随机位移 (类似 NetLogo 的 forward)
    pos += (np.random.rand(10, 2) - 0.5) * 0.1
    pos %= 1  # 边界处理：从一边出，另一边入 (Wrap)
    
    # 更新画布
    scat.set_offsets(pos)
    plt.pause(0.05)